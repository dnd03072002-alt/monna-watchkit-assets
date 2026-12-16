function fit(){
    var f=$('FORM2'),fm=f&&f.querySelector('.ladi-form');if(!fm||!f.offsetWidth)return;
    var S=f.closest('.ladi-section');if(!S)return;
    var nh=fm.scrollHeight;f.style.setProperty('height',nh+'px','important');
    var px=function(e,p,v){if(e)e.style.setProperty(p,Math.round(v)+'px','important');};
    var top=function(e){var t=0;while(e&&e!==S){t+=e.offsetTop;e=e.offsetParent;}return t;};
    var has=function(e,re){return re.test(e.textContent||'');};
    var els=[].slice.call(S.querySelectorAll('.ladi-element'));
    var CK=els.filter(function(e){return /^FORM\d+$/.test(e.id)&&e!==f&&has(e,/Perhatian semasa|Pastikan maklumat/);})[0];
    var T=els.filter(function(e){return /^GROUP\d+$/.test(e.id)&&has(e,/Bayar semasa terima barang/)&&!has(e,/Pastikan maklumat/);}).sort(function(a,b){return a.offsetHeight-b.offsetHeight;})[0];
    var fTop=top(f),g=fTop+nh+14;
    if(CK){var kids=[].slice.call(CK.querySelectorAll('.ladi-element')).filter(function(e){return e.offsetParent&&getComputedStyle(e).display!=='none'&&!/^BUTTON/.test(e.id)&&!e.closest('[id^=BUTTON]');});
      var mn=1e9,mx=0;kids.forEach(function(e){var t=e.offsetTop;mn=Math.min(mn,t);mx=Math.max(mx,t+e.offsetHeight);});
      if(kids.length){px(CK,'top',g-mn);g=g+(mx-mn)+24;}}
    var bottom=g;
    if(T){var CG=T.parentElement&&T.parentElement.closest('.ladi-element');var cgTop=CG?top(CG):0;px(T,'top',g-cgTop);bottom=g+T.offsetHeight+18;
      if(CG){px(CG,'height',bottom-cgTop);[].slice.call((CG.querySelector(':scope>.ladi-group')||CG).children).forEach(function(c){if(/^BOX\d+$/.test(c.id)&&c.offsetHeight>300)px(c,'height',bottom-cgTop);});
        var OG=CG.parentElement&&CG.parentElement.closest('.ladi-element');if(OG)px(OG,'height',bottom-top(OG));}}
    px(S,'height',bottom+29);
  }
