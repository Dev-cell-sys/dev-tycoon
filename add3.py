p=open("index.html").read()
p=p.replace("<title>Dev Tycoon</title>",'<title>Dev Tycoon</title><link rel="manifest" href="manifest.json"><meta name="theme-color" content="#ffd700">')
p=p.replace("<p>Virtual money game</p>",'<p>Virtual money game</p><div class="card"><h3 id="level"></h3><div style="background:#444;border-radius:10px"><div id="bar" style="background:#ffd700;height:18px;border-radius:10px;width:0%"></div></div><p id="nextLevel"></p><button onclick="prestige()">⭐ PRESTIGE RESET x2 Money</button></div>')
p=p.replace("let m=+localStorage.tM||0", "let mult=+localStorage.tMult||1;let m=+localStorage.tM||0")
p=p.replace("localStorage.tM=m;", "localStorage.tM=m;localStorage.tMult=mult;")
p=p.replace("function tap(){m+=tapVal;show()}", "function tap(){m+=tapVal*mult;beep();navigator.vibrate&&navigator.vibrate(30);show()} function beep(){try{let a=new AudioContext(),o=a.createOscillator();o.frequency.value=900;o.connect(a.destination);o.start();o.stop(a.currentTime+0.08)}catch(e){}} function prestige(){if(m<1000000)return alert('Reach ₦1,000,000 first!');if(confirm('Reset money/business for x2 forever?')){m=0;biz=[0,0,0,0];mult*=2;show()}}")
p=p.replace("setInterval(()=>{m+=rate();show()},1000);", "setInterval(()=>{m+=rate()*mult;show()},1000);")
p=p.replace("save()}", """let lv=m<10000?['🌱 Beginner',10000]:m<100000?['💼 Hustler',100000]:m<1000000?['💰 Millionaire',1000000]:m<100000000?['👑 Billionaire',100000000]:['🚀 Trillionaire',1000000000];
level.innerText=lv[0]+' • x'+mult+' Prestige';
bar.style.width=Math.min(100,m/lv[1]*100)+'%';
nextLevel.innerText='Next level at ₦'+lv[1].toLocaleString();
save()}""",1)
open("index.html","w").write(p)
print("3.0 READY")
