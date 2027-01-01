# Audio recording list: MT03A03_L04_S04, चित्रालेख और स्तम्भ आरेख

**All 114 lines are recorded and in the lesson**, all from the recordings given on 1 January 2027, one WAV file per Audio ID. They replace every earlier recording. The highlights, counts and movements are timed to these recordings, word by word.

- The clips in `assets/Audio/` are made from the WAV files in `voiceovers/`: silence at the ends was trimmed, all clips were set to the same loudness, and they were saved as mp3. The lesson does not use this folder or `Game Vos/` (an earlier batch), so leave both out of the upload.
- To replace a line, save the new recording in `assets/Audio/` under the same file name (mp3), then run `python3 tools/sync.py`. Highlights are tied to words and stretch with the clip. If its pauses or pace differ from the old recording, its words have to be timed again in `card.json` (`vo_words`). For the three bird screens, the time of the headline is in `app.js` (`PHASE_GATE_TITLE_AT_REF`), and for vo_well_done the movement of the bird's mouth is in `card.json` (`end_anim`, `track`).
- The text is the PPT's, word for word. In P1, the PPT gives hint lines for पोहा and asks for the same structure for पराठा, पूरी and इडली, so those nine lines were written from its pattern.
- In the counting lines (vo_t2_s4, vo_t3_s4b and vo_g7_wa3_1 to vo_g7_wa3_4), a star, a box of the bar or a child lights up on each number. If you record them again, say the numbers slowly, about one a second.
- The script sheet is `MT03A03_L04_S04_VO_Manifest.xlsx`: column A is the Audio ID (the file name), column B is the line. It lists all 114 lines in playing order.

## Listen to these before release

A speech-recognition check heard all 114 recordings as their own lines. In these six it heard one word differently, both times it listened. The recordings may still be right, so please check them by ear.

| File | Word in the script | Heard as |
|---|---|---|
| vo_t1_s3.mp3 | चुगते | चुकते |
| vo_g3_wa2.mp3 | स्तम्भ | संभव |
| vo_g7_q4.mp3 | अब | आप |
| vo_g7_wa1.mp3 | कोशिश | कोशिशिश |
| vo_g7_wa2_3.mp3 | पूरी | पोड़ी |
| vo_p1_wa2_3.mp3 | तीन (the first word) | पीम |

vo_g4_wa1.mp3 says "दण्डों", as its script does, where all the other lines say स्तम्भ. Change the script and record it again if the word should be the same everywhere.

## Cover

| File | When | Line | Length |
|---|---|---|---|
| vo_landing.mp3 | cover | नमस्ते दोस्त! मैं हूँ स्विफ्टी! आज हम चित्रालेख और स्तम्भ आरेख यानी बार ग्राफ बनाना और पढ़ना सीखेंगे। | 8.7 s |

## T1

| File | When | Line | Length |
|---|---|---|---|
| vo_t1_s1.mp3 | step 1 | माधव को तोहफ़े में एक कैमरा मिला। | 2.6 s |
| vo_t1_s3.mp3 | step 3 | माधव को खिड़की के बाहर दाना चुगते पक्षी भी बहुत सुंदर लगे। | 4.2 s |
| vo_t1_s4.mp3 | step 4 | तस्वीर में अलग-अलग पक्षी थे। माधव ने उन्हें गिनना चाहा। | 4.4 s |
| vo_t1_s5.mp3 | step 5 | लेकिन पक्षी मिले-जुले थे, इसलिए गिनना मुश्किल था। | 3.5 s |
| vo_t1_s6.mp3 | step 6 | आइए, पक्षियों को गिनने में माधव की मदद करते हैं। | 3.5 s |

## T2

| File | When | Line | Length |
|---|---|---|---|
| vo_t2_s1.mp3 | step 1 | आइए, पक्षियों का एक चित्रालेख बनाते हैं। हम हर पक्षी के लिए एक तारा बनाएँगे। यानी, एक तारा एक पक्षी को दिखाएगा। | 8.7 s |
| vo_t2_s2.mp3 | step 2 | सबसे पहले एक सीधी रेखा खींचते हैं और उसके नीचे पक्षियों के नाम लिखते हैं; कबूतर, तोता, कोयल और मोर। | 8.3 s |
| vo_t2_s3.mp3 | step 3 | पहले कबूतर गिनते हैं। हर कबूतर के लिए उसके नाम के ऊपर एक तारा बनाते हैं। | 6.0 s |
| vo_t2_s4.mp3 | step 4 | एक, दो, तीन, चार, पाँच। पाँच कबूतरों के लिए पाँच तारे। | 9.1 s |
| vo_t2_s5.mp3 | step 5 | इसी तरह अब आप हर तोते के लिए एक तारा बनाइए। | 4.3 s |
| vo_t2_s6.mp3 | step 6 | बहुत बढ़िया! अब कोयल के लिए तारे बनाइए। | 3.7 s |
| vo_t2_s7.mp3 | step 7 | शाबाश! अब मोर के लिए भी तारे बनाइए। | 3.2 s |
| vo_t2_s8.mp3 | step 8 | हमारा चित्रालेख तैयार है। इस चित्रालेख में हर तारा एक पक्षी को दर्शाता है। | 6.0 s |

## T3

| File | When | Line | Length |
|---|---|---|---|
| vo_t3_s1.mp3 | step 1 | हमने पक्षियों की गिनती चित्रालेख से दिखाई थी। आइए, अब इसी जानकारी से एक स्तम्भ आरेख यानी बार ग्राफ बनाते हैं। | 8.2 s |
| vo_t3_s2.mp3 | step 2 | सबसे पहले दो रेखाएँ खींचते हैं। आड़ी रेखा के नीचे पक्षियों के नाम लिखते हैं और खड़ी रेखा के साथ संख्याएँ लिखते हैं। | 8.3 s |
| vo_t3_s3.mp3 | step 3 | चित्रालेख में हर पक्षी के लिए एक तारा था। अब हर पक्षी के लिए एक खाना रंगेंगे। | 6.6 s |
| vo_t3_s4.mp3 | step 4 | पहले कबूतर देखते हैं। पाँच कबूतरों के लिए पाँच खाने रंगते हैं। | 4.9 s |
| vo_t3_s4b.mp3 | step 4, the count | एक, दो, तीन, चार, पाँच। पाँच कबूतरों के लिए पाँच खाने। | 8.8 s |
| vo_t3_s5.mp3 | step 5 | ये पाँचों खाने मिलकर एक स्तम्भ या एक पट्टी बनाते हैं। यह स्तम्भ पाँच कबूतरों को दर्शाता है। | 7.3 s |
| vo_t3_s6.mp3 | step 6 | इसी तरह अब आप तोते के लिए स्तम्भ बनाइए। | 3.3 s |
| vo_t3_s7.mp3 | step 7 | शाबाश! अब कोयल के लिए स्तम्भ बनाइए। | 3.4 s |
| vo_t3_s8.mp3 | step 8 | शाबाश! अब मोर के लिए भी स्तम्भ बनाइए। | 3.5 s |
| vo_t3_s9.mp3 | step 9 | बहुत बढ़िया! हमारा स्तम्भ आरेख तैयार है! हर स्तम्भ की ऊँचाई पक्षियों की संख्या बताती है। | 6.7 s |

## G1: किस पक्षी की संख्या सबसे ज़्यादा है?

| File | When | Line | Length |
|---|---|---|---|
| vo_g1_que.mp3 | question | चित्रालेख देखिए और बताइए, किस पक्षी की संख्या सबसे ज़्यादा है? उस पक्षी पर टैप कीजिए। | 6.8 s |
| vo_g1_cr.mp3 | right answer | बहुत बढ़िया! कोयल की संख्या सबसे ज्यादा है। | 3.4 s |
| vo_g1_wa1.mp3 | 1st wrong | पक्षियों के ऊपर बने तारों को ध्यान से गिनिए। | 3.4 s |
| vo_g1_wa2.mp3 | 2nd wrong | किस पक्षी के ऊपर सबसे ज़्यादा तारे हैं? | 3.1 s |
| vo_g1_wa3.mp3 | 3rd wrong | कोयल के ऊपर छह तारे हैं। ये सबसे ज़्यादा हैं। | 3.8 s |

## G2: तोते और मोर मिलाकर कितने पक्षी हैं?

| File | When | Line | Length |
|---|---|---|---|
| vo_g2_que.mp3 | question | चित्रालेख देखिए और बताइए, तोते और मोर मिलाकर कितने पक्षी हैं? सही संख्या पर टैप कीजिए। | 7.3 s |
| vo_g2_cr.mp3 | right answer | शाबाश! तीन तोते और दो मोर, मिलाकर पाँच पक्षी हैं। | 5.7 s |
| vo_g2_wa1.mp3 | 1st wrong | तोते और मोर के ऊपर बने सभी तारों को गिनिए। | 3.8 s |
| vo_g2_wa2.mp3 | 2nd wrong | तीन तोते हैं और दो मोर हैं। दोनों मिलाकर कितने पक्षी हैं? | 4.8 s |
| vo_g2_wa3.mp3 | 3rd wrong | तीन तोते और दो मोर, मिलाकर पाँच पक्षी हैं। | 4.7 s |

## G3: किस पक्षी की संख्या सबसे कम है?

| File | When | Line | Length |
|---|---|---|---|
| vo_g3_que.mp3 | question | स्तम्भ आरेख देखिए और बताइए, किस पक्षी की संख्या सबसे कम है? उस पक्षी पर टैप कीजिए। | 6.9 s |
| vo_g3_cr.mp3 | right answer | बहुत बढ़िया! मोर का स्तम्भ सबसे छोटा है। यानी, मोर की संख्या सबसे कम है। | 6.8 s |
| vo_g3_wa1.mp3 | 1st wrong | सभी पक्षियों के स्तम्भों की ऊँचाई ध्यान से देखिए। | 3.7 s |
| vo_g3_wa2.mp3 | 2nd wrong | किस पक्षी का स्तम्भ सबसे छोटा है? | 2.3 s |
| vo_g3_wa3.mp3 | 3rd wrong | मोर का स्तम्भ सबसे छोटा है। इसलिए मोर की संख्या सबसे कम है। | 5.3 s |

## G4: कबूतरों की संख्या मोरों की संख्या से कितनी ज़्यादा है?

| File | When | Line | Length |
|---|---|---|---|
| vo_g4_que.mp3 | question | स्तम्भ आरेख देखिए और बताइए, कबूतरों की संख्या मोरों की संख्या से कितनी ज़्यादा है? सही संख्या पर टैप कीजिए। | 8.3 s |
| vo_g4_cr.mp3 | right answer | बहुत बढ़िया! कबूतरों की संख्या मोरों की संख्या से तीन ज़्यादा है। | 5.7 s |
| vo_g4_wa1.mp3 | 1st wrong | कबूतर और मोर के दण्डों की ऊँचाई ध्यान से देखिए। | 4.0 s |
| vo_g4_wa2.mp3 | 2nd wrong | पाँच कबूतर हैं और दो मोर हैं। दोनों की संख्या में कितना अंतर है? | 5.2 s |
| vo_g4_wa3.mp3 | 3rd wrong | पाँच में से दो घटाने पर तीन बचते हैं। यानी, कबूतरों की संख्या मोरों की संख्या से तीन ज़्यादा है। | 7.6 s |

## G5: तालिका पढ़िए और स्तम्भ आरेख पूरा कीजिए।

| File | When | Line | Length |
|---|---|---|---|
| vo_g5_intro.mp3 | intro | इस तालिका में बच्चों के पसंदीदा खेलों की जानकारी दी गई है। आइए, इसकी मदद से स्तम्भ आरेख पूरा करते हैं। | 8.0 s |
| vo_g5_demo.mp3 | demo | तीन बच्चों को खो-खो पसंद है, इसलिए तीन खाने रंगते हैं। | 4.5 s |
| vo_g5_que.mp3 | question | अब आप तालिका पढ़िए और टेनिस के लिए स्तम्भ बनाइए। | 3.8 s |
| vo_g5_cr.mp3 | right answer | शाबाश! चार बच्चों को टेनिस पसंद है। | 3.4 s |
| vo_g5_wa1.mp3 | 1st wrong | तालिका में देखिए, कितने बच्चों को टेनिस पसंद है। | 3.3 s |
| vo_g5_wa2.mp3 | 2nd wrong | ध्यान से देखिए, चार बच्चों को टेनिस पसंद है। | 3.8 s |
| vo_g5_wa3.mp3 | 3rd wrong | चार बच्चों के लिए नीचे से चार खाने रंगिए। | 3.5 s |

## G6: तालिका पढ़िए और स्तम्भ आरेख पूरा कीजिए।

| File | When | Line | Length |
|---|---|---|---|
| vo_g6_que.mp3 | question | इस तालिका में बच्चों की पसंदीदा मिठाइयों की जानकारी दी गई है। तालिका देखिए और बर्फी के लिए स्तम्भ बनाकर स्तम्भ आरेख पूरा कीजिए। | 9.9 s |
| vo_g6_cr.mp3 | right answer | शाबाश! छह बच्चों को बर्फी पसंद है। | 3.1 s |
| vo_g6_wa1.mp3 | 1st wrong | तालिका में देखिए, कितने बच्चों को बर्फी पसंद है। | 3.4 s |
| vo_g6_wa2.mp3 | 2nd wrong | ध्यान से देखिए, छह बच्चों को बर्फी पसंद है। | 3.8 s |
| vo_g6_wa3.mp3 | 3rd wrong | छह बच्चों के लिए नीचे से छह खाने रंगिए। | 3.3 s |

## G7: चित्र देखकर चित्रालेख बनाइए।

| File | When | Line | Length |
|---|---|---|---|
| vo_g7_intro.mp3 | intro | सभी बच्चे अपना पसंदीदा नाश्ता कर रहे हैं। आइए, पता करें कि कितने बच्चों को कौन-सा नाश्ता पसंद है। | 7.4 s |
| vo_g7_wa1.mp3 | 1st wrong | फिर से कोशिश कीजिए। | 1.4 s |
| vo_g7_q1.mp3 | question, column 1 | कितने बच्चों को पोहा पसंद है? हर बच्चे के लिए एक तारा लगाइए। फिर जाँचें पर टैप कीजिए। | 6.9 s |
| vo_g7_q2.mp3 | question, column 2 | अब बताइए, कितने बच्चों को पराठा पसंद है? | 3.1 s |
| vo_g7_q3.mp3 | question, column 3 | कितने बच्चों को पूरी पसंद है? | 2.0 s |
| vo_g7_q4.mp3 | question, column 4 | अब बताइए, कितने बच्चों को इडली पसंद है? | 3.2 s |
| vo_g7_c1.mp3 | right answer, column 1 | शाबाश! चार बच्चों को पोहा पसंद है। | 3.8 s |
| vo_g7_c2.mp3 | right answer, column 2 | बहुत बढ़िया! पाँच बच्चों को पराठा पसंद है। | 3.3 s |
| vo_g7_c3.mp3 | right answer, column 3 | सही जवाब! तीन बच्चों को पूरी पसंद है। | 3.2 s |
| vo_g7_c4.mp3 | right answer, column 4 | शाबाश! दो बच्चों को इडली पसंद है। | 3.6 s |
| vo_g7_wa2_1.mp3 | 2nd wrong, column 1 | पोहा खाने वाले बच्चों को ध्यान से गिनिए। | 2.7 s |
| vo_g7_wa2_2.mp3 | 2nd wrong, column 2 | पराठा खाने वाले बच्चों को ध्यान से गिनिए। | 2.7 s |
| vo_g7_wa2_3.mp3 | 2nd wrong, column 3 | पूरी खाने वाले बच्चों को ध्यान से गिनिए। | 2.7 s |
| vo_g7_wa2_4.mp3 | 2nd wrong, column 4 | इडली खाने वाले बच्चों को ध्यान से गिनिए। | 2.8 s |
| vo_g7_wa3_1.mp3 | 3rd wrong, column 1 | एक, दो, तीन, चार। चार बच्चों को पोहा पसंद है। | 6.7 s |
| vo_g7_wa3_2.mp3 | 3rd wrong, column 2 | एक, दो, तीन, चार, पाँच। पाँच बच्चों को पराठा पसंद है। | 7.9 s |
| vo_g7_wa3_3.mp3 | 3rd wrong, column 3 | एक, दो, तीन। तीन बच्चों को पूरी पसंद है। | 5.0 s |
| vo_g7_wa3_4.mp3 | 3rd wrong, column 4 | एक, दो। दो बच्चों को इडली पसंद है। | 4.0 s |

## P1: तालिका पढ़िए और इसके लिए स्तम्भ आरेख बनाइए।

| File | When | Line | Length |
|---|---|---|---|
| vo_p1_intro.mp3 | intro | तालिका की मदद से एक स्तम्भ आरेख बनाते हैं। | 3.2 s |
| vo_p1_done.mp3 | graph complete | शाबाश! हमारा स्तम्भ आरेख तैयार है। | 3.3 s |
| vo_p1_q1.mp3 | question, column 1 | तालिका पढ़िए और पोहा खाने वाले बच्चों के लिए स्तम्भ बनाइए। | 4.7 s |
| vo_p1_q2.mp3 | question, column 2 | अब पराठे खाने वाले बच्चों के लिए स्तम्भ बनाइए। | 3.0 s |
| vo_p1_q3.mp3 | question, column 3 | अब पूरी खाने वाले बच्चों के लिए स्तम्भ बनाइए। | 3.1 s |
| vo_p1_q4.mp3 | question, column 4 | अब इडली खाने वाले बच्चों के लिए भी स्तम्भ बनाइए। | 3.3 s |
| vo_p1_wa1_1.mp3 | 1st wrong, column 1 | तालिका में देखिए, कितने बच्चों को पोहा पसंद है। | 3.5 s |
| vo_p1_wa1_2.mp3 | 1st wrong, column 2 | तालिका में देखिए, कितने बच्चों को पराठा पसंद है। | 3.5 s |
| vo_p1_wa1_3.mp3 | 1st wrong, column 3 | तालिका में देखिए, कितने बच्चों को पूरी पसंद है। | 3.5 s |
| vo_p1_wa1_4.mp3 | 1st wrong, column 4 | तालिका में देखिए, कितने बच्चों को इडली पसंद है। | 3.1 s |
| vo_p1_wa2_1.mp3 | 2nd wrong, column 1 | चार बच्चों को पोहा पसंद है। तो कितने खाने रंगने होंगे? | 3.9 s |
| vo_p1_wa2_2.mp3 | 2nd wrong, column 2 | पाँच बच्चों को पराठा पसंद है। तो कितने खाने रंगने होंगे? | 4.1 s |
| vo_p1_wa2_3.mp3 | 2nd wrong, column 3 | तीन बच्चों को पूरी पसंद है। तो कितने खाने रंगने होंगे? | 3.9 s |
| vo_p1_wa2_4.mp3 | 2nd wrong, column 4 | दो बच्चों को इडली पसंद है। तो कितने खाने रंगने होंगे? | 4.0 s |
| vo_p1_wa3_1.mp3 | 3rd wrong, column 1 | चार बच्चों के लिए नीचे से चार खाने रंगिए। | 3.7 s |
| vo_p1_wa3_2.mp3 | 3rd wrong, column 2 | पाँच बच्चों के लिए नीचे से पाँच खाने रंगिए। | 3.3 s |
| vo_p1_wa3_3.mp3 | 3rd wrong, column 3 | तीन बच्चों के लिए नीचे से तीन खाने रंगिए। | 3.3 s |
| vo_p1_wa3_4.mp3 | 3rd wrong, column 4 | दो बच्चों के लिए नीचे से दो खाने रंगिए। | 3.1 s |

## P2: सबसे ज़्यादा बच्चों को कौन-सा नाश्ता पसंद है?

| File | When | Line | Length |
|---|---|---|---|
| vo_p2_que.mp3 | question | स्तम्भ आरेख देखिए और बताइए, सबसे ज़्यादा बच्चों को कौन-सा नाश्ता पसंद है? सही चित्र पर टैप कीजिए। | 8.0 s |
| vo_p2_cr.mp3 | right answer | शाबाश! सबसे ज़्यादा बच्चों को पराठा पसंद है। | 3.9 s |
| vo_p2_wa1.mp3 | 1st wrong | सभी स्तम्भों की ऊँचाई ध्यान से देखिए। | 3.2 s |
| vo_p2_wa2.mp3 | 2nd wrong | किस नाश्ते का स्तम्भ सबसे ऊँचा है? | 2.7 s |
| vo_p2_wa3.mp3 | 3rd wrong | पराठे का स्तम्भ सबसे ऊँचा है। इसलिए सबसे ज़्यादा बच्चों को पराठा पसंद है। | 5.5 s |

## P3: सबसे कम पसंद किया जाने वाला नाश्ता कौन-सा है?

| File | When | Line | Length |
|---|---|---|---|
| vo_p3_que.mp3 | question | स्तम्भ आरेख देखिए और बताइए, सबसे कम पसंद किया जाने वाला नाश्ता कौन-सा है? सही चित्र पर टैप कीजिए। | 8.0 s |
| vo_p3_cr.mp3 | right answer | शाबाश! सबसे कम पसंद किया जाने वाला नाश्ता इडली है। | 4.7 s |
| vo_p3_wa1.mp3 | 1st wrong | सभी स्तम्भों की ऊँचाई ध्यान से देखिए। | 2.9 s |
| vo_p3_wa2.mp3 | 2nd wrong | किस नाश्ते का स्तम्भ सबसे छोटा है? | 2.4 s |
| vo_p3_wa3.mp3 | 3rd wrong | इडली का स्तम्भ सबसे छोटा है। इसलिए सबसे कम बच्चों को इडली पसंद है। | 5.3 s |

## P4: एक-एक करके खिलौने पकड़िए और स्तम्भ आरेख बनाइए।

| File | When | Line | Length |
|---|---|---|---|
| vo_p4_intro.mp3 | the bird says what to do | आज माधव बाज़ार से अपने और अपने दोस्तों के लिए खिलौने लाया। माधव के पास कौन-से खिलौने कितने हैं? चलिए, जानने के लिए एक-एक करके खिलौने पकड़िए और स्तम्भ आरेख बनाइए। | 12.5 s |
| vo_p4_done.mp3 | all 14 toys are caught | वाह! आपने सारे खिलौने पकड़ लिए और स्तम्भ आरेख भी बना लिया। | 5.2 s |
| vo_p4_que_1.mp3 | question 1 | सबसे कम कौन-सा खिलौना है? | 2.1 s |
| vo_p4_wa1_1.mp3 | 1st wrong, question 1 | सभी स्तम्भों की ऊँचाई ध्यान से देखिए। | 3.0 s |
| vo_p4_wa2_1.mp3 | 2nd wrong, question 1 | किस खिलौने का स्तम्भ सबसे छोटा है? | 2.5 s |
| vo_p4_que_2.mp3 | question 2 | सबसे ज़्यादा कौन-सा खिलौना है? | 2.1 s |
| vo_p4_wa1_2.mp3 | 1st wrong, question 2 | सभी स्तम्भों की ऊँचाई ध्यान से देखिए। | 3.0 s |
| vo_p4_wa2_2.mp3 | 2nd wrong, question 2 | किस खिलौने का स्तम्भ सबसे ऊँचा है? | 2.7 s |

## End and phase screens

| File | When | Line | Length |
|---|---|---|---|
| vo_well_done.mp3 | end screen | शाबाश! आपने कर दिखाया। | 2.9 s |
| vo_pt_tutorial.mp3 | before T1 | ध्यान से देखिए और मेरे साथ जानिए। चलिए, शुरू करें! | 4.5 s |
| vo_pt_guided.mp3 | before G1 | बहुत बढ़िया! अब हम साथ मिलकर शुरू करते हैं। चलिए, साथ में करें! | 4.6 s |
| vo_pt_practice.mp3 | before P1 and before P4 | वाह! अब आपकी बारी। | 2.1 s |
