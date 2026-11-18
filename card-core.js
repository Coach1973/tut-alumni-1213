/* 南應大校友會邀請卡：共用版面（card.html 與 maker 共用，改這裡兩邊同步） */
window.TUT = {
  FONTS: "https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=Ma+Shan+Zheng&family=Noto+Sans+TC:wght@400;700&family=Noto+Serif+TC:wght@500;700;900&display=swap",
  esc(s){return String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]))},
  sizeFor(name){const n=[...name].length;return ({1:240,2:230,3:190,4:150,5:125})[n]||Math.max(90,Math.floor(640/n))},
  stageHTML(name){
    return '<div class="cardsh"></div><div class="card"><i class="ov ov1"></i><i class="ov ov2"></i></div>'+
    '<p class="abs en">ANNUAL MEETING &amp; CHRISTMAS</p>'+
    '<h1 class="abs title">南應大校友會</h1>'+
    '<p class="abs event">2026 會員大會暨聖誕餐會</p>'+
    '<p class="abs orn">❄ ✦ ❄</p>'+
    '<div class="abs pill">誠摯邀請尊榮校友</div>'+
    '<div class="abs wash"></div>'+
    '<div class="abs name" style="font-size:'+this.sizeFor(name)+'px">'+this.esc(name)+'</div>'+
    '<div class="abs under"></div>'+
    '<div class="abs panel"></div>'+
    '<p class="abs dt">115年12月13日(日)</p>'+
    '<p class="abs tm" style="left:260px;width:560px">下午 2:40 起報到<br>晚上 6:30 聖誕璀璨餐會</p>'+
    '<div class="abs sep"></div>'+
    '<p class="abs pl">府城滿福婚宴會館 三樓</p>'+
    '<p class="abs ad">臺南市永康區中正北路 403 號</p>'+
    '<p class="abs bye">期待您的蒞臨</p>';
  }
};
