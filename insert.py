code = """
function showRewardAd(){if(window.AppInventor){window.AppInventor.setWebViewString('showAd')}else{alert('Open inside the app to watch ad')}}
function giveAdReward(){m+=5000;msg.innerText='Ad reward +5000!';show()}
let adBtn=document.createElement('button');adBtn.innerText='Watch Ad +5000';adBtn.onclick=showRewardAd;document.querySelector('.card').appendChild(adBtn);
"""
html = open('index.html').read()
if 'giveAdReward' not in html:
    html = html.replace('</script>', code + '</script>')
    open('index.html','w').write(html)
    print('INSERTED')
else:
    print('ALREADY THERE')
