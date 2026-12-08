'use strict';
const ENDPOINT = '/api/feedback';
const form = document.getElementById('feedback-form');
const result = document.getElementById('result');
const notice = document.getElementById('availability');
const send = document.getElementById('send');
const airport = form.elements.namedItem('airport');
const selected = new URLSearchParams(location.search).get('airport');
if (selected && Array.from(airport.options).some(option => option.value === selected)) airport.value = selected;

async function checkAvailability() {
  try {
    const response = await fetch(ENDPOINT, { headers: { accept: 'application/json' } });
    const data = await response.json();
    if (!response.ok || !data.configured) throw new Error(data.message || '投稿服务尚未配置');
    notice.textContent = '投稿服务已连接。投稿会先进入审核队列，审核通过后才会公开。';
    notice.className = 'notice ready';
    send.disabled = false;
    send.textContent = '提交问题';
  } catch {
    notice.textContent = '投稿服务尚未配置。当前不会发送或保存内容；可以先下载投稿草稿。';
    send.textContent = '投稿通道未开放';
  }
}
checkAvailability();

form.addEventListener('submit', async event => {
  event.preventDefault();
  if (!form.reportValidity() || send.disabled) return;
  send.disabled = true;
  send.textContent = '提交中…';
  result.textContent = '';
  const payload = Object.fromEntries(new FormData(form));
  try {
    const response = await fetch(ENDPOINT, { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(payload) });
    const data = await response.json();
    if (!response.ok) throw new Error(data.message || '提交失败');
    form.reset();
    result.textContent = `投稿已收到（编号 ${data.id.slice(0, 8)}），审核后会决定是否公开。`;
    send.textContent = '提交问题';
    send.disabled = false;
  } catch (error) {
    result.textContent = error.message || '提交失败，请稍后再试。';
    send.disabled = false;
    send.textContent = '提交问题';
  }
});

document.getElementById('download').addEventListener('click', () => {
  if (!form.reportValidity()) return;
  const data = Object.fromEntries(new FormData(form));
  delete data.consent;
  delete data.website;
  data.airportName = airport.selectedOptions[0].textContent;
  data.timeZone = 'Asia/Shanghai';
  data.status = '本地投稿草稿，尚未提交';
  const url = URL.createObjectURL(new Blob([JSON.stringify(data, null, 2)], { type: 'application/json;charset=utf-8' }));
  const link = document.createElement('a');
  link.href = url;
  link.download = 'speedrank-feedback-draft.json';
  document.body.append(link);
  link.click();
  link.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
  result.textContent = '已生成下载文件；内容未发送到服务器，请妥善保管。';
});
