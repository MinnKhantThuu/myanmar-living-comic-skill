# Myanmar Living Comic အသုံးပြုနည်း

မြန်မာ EPUB စာအုပ်ကို ဇာတ်ကောင်ခွဲခြမ်းမှု၊ color comic၊ Howard အသံ၊ ChatCut edit နှင့် YouTube / TikTok video နှစ်မျိုးအထိ အစအဆုံးလုပ်ပေးရန် agent သုံး workflow skill ဖြစ်သည်။ စာအုပ်အပြည့်လုပ်ခိုင်းလျှင် သတ်မှတ်ထားသော အခန်းအားလုံးပြီးအောင် ဆက်လုပ်ရန် ရေးထားသည်။

## ထည့်သွင်းခြင်း

Codex သို့မဟုတ် skill installer ပါသော agent ကို ဒီလိုပြောနိုင်သည်။

> https://github.com/MinnKhantThuu/myanmar-living-comic-skill ထဲက `skills/myanmar-living-comic` ကို install လုပ်ပေးပါ။ ပြီးရင် `$myanmar-living-comic` သုံးပြီး ကျွန်ုပ်ပေးမယ့် EPUB ကို စာမချန်ဘဲ comic စာအုပ်၊ Howard အသံ၊ editable ChatCut project၊ YouTube နဲ့ TikTok MP4 နှစ်မျိုးအထိ အပြီးလုပ်ပေးပါ။ အစဆုံး လိုအပ်တဲ့ tool နဲ့ ဖိုင်တွေ စစ်ပေးပါ။

ကိုယ်တိုင်ထည့်မည်ဆိုလျှင် `skills/myanmar-living-comic` folder ကို ကိုယ့် Codex skills folder၊ ပုံမှန်အားဖြင့် `~/.codex/skills/` ထဲသို့ ကူးထည့်နိုင်သည်။ နောက် turn တွင် skill ကို ရှာသုံးနိုင်သည်။

## လိုအပ်ချက်

ကိုယ်သုံးခွင့်ရှိသော EPUB၊ အသုံးပြုခွင့်ရှိသော အသံ reference နှင့် transcript၊ ဦးမိုးဖောင့် သို့မဟုတ် ကိုယ်တောင်းဆိုထားသော ဖောင့်၊ Howard runtime/model၊ ပုံထုတ်နိုင်သော tool၊ Myanmar စာမှန်ကန်စွာထည့်နိုင်သော renderer နှင့် ChatCut ချိတ်ဆက်မှုတို့ လိုသည်။ အသုံးပြုသူတစ်ဦးစီ၏ စက်နှင့် account အခြေအနေကို အရင်စစ်သည်။

ဒီ package ထဲမှာ တခြားသူရဲ့စာအုပ်၊ comic scan၊ အသံဖိုင်၊ ဖောင့်ဖိုင်၊ model နှင့် လျှို့ဝှက်အချက်အလက်တို့ မပါပါ။ Skill ထည့်လိုက်ရုံဖြင့် ပြင်ပ service account ရလာခြင်း မဟုတ်ပါ။

## လုပ်ဆောင်ပုံ

စာအုပ်တစ်အုပ်လုံးဖတ်ပြီး narrator နှင့် ဇာတ်ကောင်များကို ဆုံးဖြတ်သည်။ ထိုစာအုပ်အတွက် ဇာတ်ကောင်ပုံနှင့် အသံကို တစ်ကြိမ်သတ်မှတ်ပြီး အခန်းများတစ်လျှောက် တည်ငြိမ်အောင် ဆက်သုံးသည်။ Narration၊ ပြောစာ၊ အတွေးနှင့် attribution ကို အပြည့်ထည့်ပြီး မူရင်းစာ ကျန်/ထပ်မနေစေရန် စစ်သည်။

ဇာတ်အလိုက် comic page layout ပြောင်းသည်။ စာကို ပုံထုတ်တဲ့ model ထံ ရေးခိုင်းခြင်းအစား editable lettering အဆင့်တွင် Myanmar shaping နှင့် ဖောင့်အမှန်သုံးသည်။ ဇာတ်လမ်းထဲက အသံဖြစ်ရပ်အတွက် ပုံကွက်နှင့် အသံအမှန် ထည့်သည်။ နောက်ခံတေးနှင့် ambience ကို လိုသည့်အချိန်မှသာ ထည့်သည်။

နောက်ဆုံးမှာ comic book ဖိုင်၊ YouTube 1920×1080 MP4၊ TikTok 1080×1920 MP4၊ editable project နှင့် စစ်ဆေးထားသော မှတ်တမ်းများ ပေးသည်။ အသံထွက်နှင့် သရုပ်ဆောင်မှုကို လူနားထောင်လက်ခံခြင်းက technical file check နှင့် သီးခြားဖြစ်သည်။

[အဆင့်လိုက် workflow အပြည့်အစုံ](skills/myanmar-living-comic/references/workflow.md) နှင့် [setup လမ်းညွှန်](skills/myanmar-living-comic/references/setup.md) ကို agent က ဖတ်ပြီး လုပ်ဆောင်ရမည်။ စာအုပ်ထုတ်လုပ်ရေး project များကို ဒီ public repo အပြင်ဘက်မှာ သီးခြားသိမ်းရန် ဖြစ်သည်။
