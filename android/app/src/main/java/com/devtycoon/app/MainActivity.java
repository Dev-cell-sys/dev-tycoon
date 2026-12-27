package com.devtycoon.app;
import android.app.Activity; import android.os.Bundle; import android.webkit.*; import android.widget.Toast;
import com.google.android.gms.ads.*; import com.google.android.gms.ads.rewarded.*;
public class MainActivity extends Activity {
 WebView web; RewardedAd rewarded;
 public class Bridge { @JavascriptInterface public void setWebViewString(String s){ if("showAd".equals(s)) runOnUiThread(()->showAd()); } }
 void loadAd(){ RewardedAd.load(this,"ca-app-pub-3940256099942544/5224354917",new AdRequest.Builder().build(),new RewardedAdLoadCallback(){
  public void onAdLoaded(RewardedAd ad){ rewarded=ad; Toast.makeText(MainActivity.this,"Ad loaded ready",Toast.LENGTH_SHORT).show(); }
  public void onAdFailedToLoad(LoadAdError e){ rewarded=null; Toast.makeText(MainActivity.this,"Ad failed: "+e.getCode()+" "+e.getMessage(),Toast.LENGTH_LONG).show(); } }); }
 void showAd(){ if(rewarded==null){ Toast.makeText(this,"Ad loading, try again",Toast.LENGTH_SHORT).show(); loadAd(); return; }
  rewarded.setFullScreenContentCallback(new FullScreenContentCallback(){ public void onAdDismissedFullScreenContent(){ loadAd(); } });
  rewarded.show(this,item->web.evaluateJavascript("giveAdReward()",null)); rewarded=null; }
 protected void onCreate(Bundle b){ super.onCreate(b); MobileAds.initialize(this,s->{});
  web=new WebView(this); web.getSettings().setJavaScriptEnabled(true); web.getSettings().setDomStorageEnabled(true);
  web.addJavascriptInterface(new Bridge(),"AppInventor"); setContentView(web);
  web.loadUrl("file:///android_asset/index.html"); loadAd(); }
}
