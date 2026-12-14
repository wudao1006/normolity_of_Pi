#!/usr/bin/env node
'use strict';

const http = require('node:http');
const fs = require('node:fs');
const path = require('node:path');
const { spawn } = require('node:child_process');

const HOST = '127.0.0.1';
const DEFAULT_PORT = 31415;
const CACHE_FILE = path.join(__dirname, 'pi-search-cache.json');

function validateQuery(value) {
  const query = String(value ?? '').trim();
  if (!/^\d{1,11}$/.test(query)) {
    throw new Error('请输入 1–11 位十进制数字，可包含前导零。');
  }
  return query;
}

function loadCache() {
  try {
    return JSON.parse(fs.readFileSync(CACHE_FILE, 'utf8'));
  } catch {
    return {};
  }
}

function saveCache(cache) {
  try {
    fs.writeFileSync(CACHE_FILE, JSON.stringify(cache, null, 2), 'utf8');
  } catch {
    // 缓存失败不应影响查询。
  }
}

function htmlToText(html) {
  return html
    .replace(/<script[\s\S]*?<\/script>/gi, ' ')
    .replace(/<style[\s\S]*?<\/style>/gi, ' ')
    .replace(/<[^>]+>/g, ' ')
    .replace(/&quot;/g, '"')
    .replace(/&nbsp;/g, ' ')
    .replace(/&lt;/g, '<')
    .replace(/&gt;/g, '>')
    .replace(/&amp;/g, '&')
    .replace(/\s+/g, ' ')
    .trim();
}

async function searchPiSearch(query) {
  const body = new URLSearchParams({
    s: query,
    o: 'searchdigits',
    n: '2',
    c: 'pi',
    submit: 'submit',
  });

  const response = await fetch('https://pisearch.org/pi.asp', {
    method: 'POST',
    headers: {
      'content-type': 'application/x-www-form-urlencoded',
      'user-agent': 'PiDailySearch/1.0 (personal lookup tool)',
    },
    body,
    signal: AbortSignal.timeout(30000),
  });

  if (!response.ok) throw new Error(`远程搜索返回 HTTP ${response.status}`);
  const text = htmlToText(await response.text());
  const found = text.match(/appears at the ([\d,]+)(?:st|nd|rd|th) decimal digit of Pi/i);
  const notFound = /was not found in the first 2,000,000,000 decimal digits of Pi/i.test(text);

  if (found) {
    const position = Number(found[1].replaceAll(',', ''));
    const resultArea = text.slice(text.indexOf('Results:'), text.indexOf('Search time'));
    const contextMatch = resultArea.match(new RegExp(`(${query}\\s*[0-9 ]{0,40})`, 'i'));
    return {
      query,
      found: true,
      position,
      context: contextMatch ? contextMatch[1].replace(/\s+/g, '') : '',
      searchedDigits: 2_000_000_000,
      source: 'Irrational Numbers Search Engine',
      sourceUrl: 'https://pisearch.org/',
    };
  }

  if (notFound) {
    return {
      query,
      found: false,
      searchedDigits: 2_000_000_000,
      source: 'Irrational Numbers Search Engine',
      sourceUrl: 'https://pisearch.org/',
    };
  }

  throw new Error('无法识别远程搜索结果，网站格式可能已改变。');
}

async function search(query) {
  const cache = loadCache();
  if (cache[query]) return { ...cache[query], cached: true };
  const result = await searchPiSearch(query);
  cache[query] = { ...result, cached: false, checkedAt: new Date().toISOString() };
  saveCache(cache);
  return result;
}

function json(res, status, value) {
  const body = JSON.stringify(value);
  res.writeHead(status, {
    'content-type': 'application/json; charset=utf-8',
    'content-length': Buffer.byteLength(body),
    'cache-control': 'no-store',
  });
  res.end(body);
}

const PAGE = `<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>π 数字串查询</title>
  <style>
    :root { color-scheme: light; font-family: system-ui,"Microsoft YaHei",sans-serif; }
    body { margin:0; min-height:100vh; display:grid; place-items:center; background:#f4f6fb; color:#182033; }
    main { width:min(620px,calc(100% - 32px)); background:white; border-radius:18px; padding:30px; box-shadow:0 16px 50px #18203318; }
    h1 { margin:0 0 8px; font-size:30px; }
    .sub { color:#63708a; margin:0 0 24px; line-height:1.6; }
    form { display:flex; gap:10px; }
    input { flex:1; min-width:0; font:inherit; font-size:20px; letter-spacing:1px; padding:13px 15px; border:1px solid #cbd3e3; border-radius:10px; }
    button { font:inherit; border:0; border-radius:10px; padding:0 22px; background:#315efb; color:white; cursor:pointer; }
    button:disabled { opacity:.55; cursor:wait; }
    #result { margin-top:22px; border-radius:12px; padding:18px; background:#f6f8fc; line-height:1.7; min-height:54px; }
    .position { font-size:28px; font-weight:700; color:#1746e0; }
    .warn { color:#9b5b00; }
    .error { color:#b42318; }
    .digits { font-family:ui-monospace,Consolas,monospace; word-break:break-all; }
    small { color:#63708a; }
    a { color:#315efb; }
  </style>
</head>
<body>
<main>
  <h1>π 数字串查询</h1>
  <p class="sub">输入 1–11 位数字，查询它在 π 小数部分中的首次位置。位置从小数点后第一位开始计数。</p>
  <form id="form">
    <input id="q" inputmode="numeric" autocomplete="off" maxlength="11" placeholder="例如：1415926535" autofocus>
    <button id="go">查询</button>
  </form>
  <div id="result">等待查询。</div>
</main>
<script>
const form=document.querySelector('#form'), input=document.querySelector('#q'), button=document.querySelector('#go'), out=document.querySelector('#result');
const fmt=n=>new Intl.NumberFormat('zh-CN').format(n);
form.addEventListener('submit',async e=>{
  e.preventDefault();
  const q=input.value.trim();
  if(!/^\\d{1,11}$/.test(q)){out.innerHTML='<span class="error">请输入 1–11 位数字。</span>';return;}
  button.disabled=true; out.textContent='正在查询远程索引…';
  try{
    const r=await fetch('/api/search?q='+encodeURIComponent(q)).then(async x=>{const j=await x.json();if(!x.ok)throw new Error(j.error);return j;});
    if(r.found){
      out.innerHTML='<div>首次位置</div><div class="position">第 '+fmt(r.position)+' 位</div>'+(r.context?'<div class="digits">'+r.context+'</div>':'')+'<small>来源：<a target="_blank" href="'+r.sourceUrl+'">'+r.source+'</a>；检索范围前 '+fmt(r.searchedDigits)+' 位'+(r.cached?'；本地缓存命中':'')+'</small>';
    }else{
      out.innerHTML='<div class="warn">在该远程索引的前 '+fmt(r.searchedDigits)+' 位中未找到。</div><small>这不代表该数字串在 π 中不存在，只表示超出了当前公共查询源的覆盖或尚未出现。</small>';
    }
  }catch(err){out.innerHTML='<span class="error">查询失败：'+err.message+'</span>';}
  finally{button.disabled=false;}
});
</script>
</body>
</html>`;

function startServer(port = DEFAULT_PORT, openBrowser = true) {
  const server = http.createServer(async (req, res) => {
    const url = new URL(req.url, `http://${HOST}:${port}`);
    if (req.method === 'GET' && url.pathname === '/') {
      res.writeHead(200, { 'content-type': 'text/html; charset=utf-8' });
      res.end(PAGE);
      return;
    }
    if (req.method === 'GET' && url.pathname === '/api/search') {
      try {
        const query = validateQuery(url.searchParams.get('q'));
        json(res, 200, await search(query));
      } catch (error) {
        json(res, 400, { error: error.message });
      }
      return;
    }
    res.writeHead(404).end('Not found');
  });

  server.listen(port, HOST, () => {
    const url = `http://${HOST}:${port}/`;
    console.log(`π 查询工具已启动：${url}`);
    console.log('按 Ctrl+C 停止。');
    if (openBrowser && process.platform === 'win32') {
      spawn('cmd.exe', ['/c', 'start', '', url], { detached: true, stdio: 'ignore' }).unref();
    }
  });
}

async function main() {
  const args = process.argv.slice(2);
  if (args[0] && /^\d+$/.test(args[0])) {
    try {
      const result = await search(validateQuery(args[0]));
      if (result.found) {
        console.log(`${result.query} 首次出现在 π 小数点后第 ${result.position.toLocaleString('zh-CN')} 位。`);
      } else {
        console.log(`前 ${result.searchedDigits.toLocaleString('zh-CN')} 位中未找到 ${result.query}。`);
      }
    } catch (error) {
      console.error(error.message);
      process.exitCode = 1;
    }
    return;
  }

  const portArg = args.find(x => x.startsWith('--port='));
  const port = portArg ? Number(portArg.slice(7)) : DEFAULT_PORT;
  startServer(port, !args.includes('--no-open'));
}

main();
