# Brief: travel phrase data for "Аялалын орчуулагч"

A Mongolian family (father, mother, teenage/young daughter) travels Jan 2027: a few days in Shanghai, then Thailand (Bangkok + a beach area). The app shows each phrase as a card: Mongolian on top, the foreign sentence large, then pronunciation, with a button that reads it aloud and a button that shows it full-screen to a taxi driver, waiter, pharmacist etc. Phrases must be what a traveller actually SAYS or SHOWS to a local, in short, natural, polite spoken form.

## Output
Write ONE file per category: `/home/user/tt-repo/data/<id>.json`, UTF-8, exactly:
{"id":"<id>","name":"<Mongolian name given>","items":[ [mn, en, zh, pinyin, th, th_rom], ... ]}

Six strings per item, in this order:
1. mn  — natural Mongolian Cyrillic, how a Mongolian would say it. Questions END WITH "?" (the app uses this to choose the Thai female question particle).
2. en  — natural English.
3. zh  — Simplified Chinese, natural mainland spoken style (Shanghai is fine with Mandarin).
4. pinyin — with tone marks, words separated by spaces like "wǒ yào zhège", "qǐng gěi wǒ càidān". Keep ？！ etc. as ? ! .
5. th  — Thai, polite, MALE speaker form: first person ผม, sentence-final ครับ (statements AND questions, e.g. "...ไหมครับ", "...ที่ไหนครับ"). Short exclamations ("Help!") may omit ครับ. NEVER use ดิฉัน, ค่ะ, คะ, ฉัน (the app converts male→female automatically by replacing ผม→ดิฉัน and ครับ→ค่ะ/คะ).
   IMPORTANT: ผม also means "hair" — DO NOT write any phrase about hair (haircut, hair dryer…) because the converter would break it. Also avoid any other word containing the letters ผม or ครับ in another meaning.
6. th_rom — simple Paiboon-style romanization with tone marks, syllables of one word joined by "-", words by spaces, matching these examples:
   "sà-wàt-dii khráp", "khàwp-khun khráp", "phǒm mâi khâo-jai khráp", "hâwng-náam yùu thîi-nǎi khráp", "an-níi raa-khaa thâo-rài khráp", "khǎw náam-plàao khráp", "pə̀ət mí-tə̂ə dûai khráp", "khʉʉ à-rai khráp".
   Must contain "phǒm" exactly where th has ผม and "khráp" exactly where th has ครับ.

## Quality rules
- Accuracy is the top priority: a wrong Chinese or Thai sentence shown to a stranger is worse than none. Use common, natural wording a local would immediately understand. Double-check tones/romanization.
- Short: usually 2–10 words. One idea per phrase. No numbered placeholders like [X]; where a slot is needed use a concrete common example or a generic word ("this", "here", "this address").
- Practical for THIS trip: Shanghai (metro, Didi, Alipay/WeChat Pay, Bund, Disneyland, dumplings) and Thailand (Grab, tuk-tuk, BTS/MRT, 7-Eleven, temples dress code, islands/boats, massage, street food, spicy level). Include both "I say" phrases and short answers/questions you need to understand ("Yes", "No", "How many people?").
- No duplicates (within your files, and avoid repeating the 36 seed phrases below more than once overall — you may include a seed phrase only in its own category).
- Exactly the requested count per category (±2).
- Family-friendly; include daughter/child needs where relevant.

## Seed phrases already in the app (keep style consistent; you may reuse them in their category)
["Сайн байна уу","Hello","你好","nǐ hǎo","สวัสดีครับ","sà-wàt-dii khráp"]
["Би ойлгохгүй байна","I don't understand","我听不懂","wǒ tīng bù dǒng","ผมไม่เข้าใจครับ","phǒm mâi khâo-jai khráp"]
["Бие засах газар хаана байна?","Where is the restroom?","洗手间在哪里？","xǐshǒujiān zài nǎlǐ?","ห้องน้ำอยู่ที่ไหนครับ","hâwng-náam yùu thîi-nǎi khráp"]
["Халуун ногоогүй","Not spicy, please","不要辣","bú yào là","ไม่เผ็ดครับ","mâi phèt khráp"]
["Тоолуураар явна уу","Please use the meter","请打表","qǐng dǎbiǎo","เปิดมิเตอร์ด้วยครับ","pə̀ət mí-tə̂ə dûai khráp"]

## Finish
After writing each file, validate it with:
  python3 /home/user/tt-repo/data/check.py /home/user/tt-repo/data/<id>.json
and fix every reported problem. Then re-read your Thai and Chinese once more for naturalness and correctness.
Report back only: file names, item counts, and anything you were unsure about (max 10 lines).
