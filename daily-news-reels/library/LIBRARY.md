# Cockroach Biceps b-roll library

Naming: `<topic>_<what-it-shows>_<nn>.jpg`, lowercase, words joined with `-`, no spaces.
Most pictures are AI illustrations ("सांकेतिक तस्वीर (AI)"). No real people unless noted.

**Flags in file names:** `_realface` = shows a real politician (real photo or AI likeness): avoid; if used, tick YouTube "altered content" for AI and never pair with words like FAKE. `_brand-logo` = a company name/logo is visible: use the `_no-brand` copy. Real press photos may be copyrighted: prefer the AI/crop versions.

| File | Shows | Good for |
|---|---|---|
| `01-UP-Politics/up_ram-mandir-ai_01_crop.jpg` | AI Ram Mandir style temple, blue sky, small crowd (crop, no faces) | Ayodhya, Ram Mandir, UP politics |
| `01-UP-Politics/up_ips-cap-transfer_01_crop.jpg` | IPS officer's cap on a desk, "IPS TRANSFER" name plate, police in background | IPS/IAS transfers, police news (has printed text) |
| `01-UP-Politics/up_lucknow-lok-bhavan-night_01_photo.jpg` | Lucknow Lok Bhavan lit up at night with statue (real photo) | Lucknow, UP government; check copyright before use |
| `01-UP-Politics/up_ram-mandir-devotees_01_pressphoto.jpg` | Ram Mandir Ayodhya with devotees climbing steps (looks like a news agency photo) | avoid (likely copyrighted); use the AI crop |
| `01-UP-Politics/up_yogi-tribute-statue_01_realface.jpg` | Yogi paying tribute at a martyr's statue (press photo) | avoid (real face, copyright) |
| `01-UP-Politics/up_yogi-press_01_realface.jpg` | Yogi speaking at a press event (press photo) | avoid (real face, copyright) |
| `01-UP-Politics/up_collage-5-news_01_realface.jpg` | AI collage of 29 Nov UP news, incl. Akhilesh praying at the temple | avoid: shows Akhilesh's Ram Mandir visit before it has happened (12 Dec); use the crops |
| `01-UP-Politics/up_ayodhya-temple-vidhan-bhavan_01_crop.jpg` | Ram temple style shrine and Lucknow Vidhan Bhavan at sunset (crop, no faces, landscape, small) | UP politics, Ayodhya, Lucknow, assembly |
| `01-UP-Politics/up_factory-aerial_02_no-brand.jpg` | aerial view of a large factory campus, company signs blurred | Make in UP, investment, industry, jobs |
| `01-UP-Politics/up_factory-aerial_01_brand-logo.jpg` | same factory with company name visible | avoid (brand) |
| `01-UP-Politics/up_yogi-vs-akhilesh-party-flags_01_realface.jpg` | Yogi vs Akhilesh with BJP and SP flags and symbols | avoid (real faces, party symbols; looks like press photos) |
| `01-UP-Politics/up_yogi-vs-akhilesh-ayodhya_01_realface.jpg` | Yogi vs Akhilesh with temple, Vidhan Bhavan, factory | avoid; use the `_crop` version instead |
| `01-UP-Politics/up_akhilesh-press_01_realface.jpg` | Akhilesh Yadav at a press conference (looks like a news agency photo) | avoid (real face, likely copyrighted) |
| `09-Sports/sports_cricket-stadium-night_01.jpg` | empty cricket stadium under floodlights, pitch with stumps | cricket, sports, any match news |
| `03-Share-Market-Business/business_deal-handshake-office_01.jpg` | AI: business people shaking hands in a modern office, city view (fictional people) | investment deals, MoUs, corporate news, Make in UP, jobs |
| `03-Share-Market-Business/industry_cnc-factory_01.jpg` | modern CNC machine shop, sparks on a gear, workers far away (machine brand blurred) | manufacturing, industry, PMI, exports, Make in India/UP |
| `03-Share-Market-Business/industry_car-factory-welding_01_photo.jpg` | worker welding a car body on an assembly line, sparks (looks like a real photo; small brand on cap) | auto sales, manufacturing; check copyright, prefer the CNC image |
| `11-Generic/city_aerial-roads-flyover_01.jpg` | AI aerial of an Indian city with wide roads, flyover, greenery | infrastructure, roads, city development, UP cities |
| `11-Generic/city_highrise-aerial_01_stock.jpg` | aerial of high-rise towers and a golf course in haze (looks like a stock photo, small) | real estate, NCR, housing; check licence |
| `03-Share-Market-Business/market_bear-red-screen_02_no-numbers.jpg` | BSE building, red bear statue, red falling chart (no numbers) | market fall, Sensex/Nifty down |
| `03-Share-Market-Business/rupee_dollar-scale_01.jpg` | ₹ and $ on a balance scale over notes | rupee vs dollar |
| `03-Share-Market-Business/coal_mine-trucks_01.jpg` | open-cast coal mine, dumpers, excavator | coal, mining, Coal India, PSU |
| `03-Share-Market-Business/market_sectors-up-down_gfx_01.jpg` | our graphic: green line up ("IT"), red line down ("Media", "Bank"), no numbers | sector moves, one up one down; edit labels in b29/make_gfx.py |
| `03-Share-Market-Business/economy_calendar-gdp-rbi_gfx_01.jpg` | our graphic: calendars "30 NOV GDP" and "4 DEC RBI Policy", rising gold bars | only for this date pair; remake for new dates |
| `03-Share-Market-Business/market_red-chart-monitor_01.jpg` | AI: close-up of a monitor with a falling red line chart, dark trading room (axis numbers blurred, not real) | market fall, Sensex/Nifty down, volatility |
| `03-Share-Market-Business/market_trader-panic-red-board_01.jpg` | AI: trader holding his head, red falling board behind, others on phones (fictional people) | market crash, investor loss, panic selling |
| `03-Share-Market-Business/business_rbi-tower-mumbai-aerial_01_photo.jpg` | RBI tower, Mumbai, aerial at golden hour with the harbour (looks like a real photo) | RBI policy, repo rate, banking; CAUTION: check copyright, prefer an AI version |
| `03-Share-Market-Business/market_bse-building_01_pressphoto_brand-logo.jpg` | BSE building from below with BSE logo (newspaper-style press photo) | AVOID: press photo + logo; reference only |
| `03-Share-Market-Business/market_nifty-crash-traders_01_wrong-numbers.jpg` | AI: three people holding heads before a "NIFTY 50" crash screen with BSE building | AVOID as is: fake index numbers baked in (-88.23, -34.08% etc.); use only with numbers blurred |
| `04-Gold-Silver/gold_silver-bars-jewellery_01.jpg` | gold and silver bars with gold jewellery | gold/silver prices |
| `05-Oil-Energy/oil_tanker-barrels_01.jpg` | crude tanker at sea, "CRUDE OIL" barrels | crude oil, Brent, shipping |
| `12-Environment/env_planting-tree_01.jpg` | many hands planting a sapling, golden light | environment hope, plantation drives, solutions |
| `12-Environment/env_dry-pond_01.jpg` | cracked dry pond, stone ghat, clay pot, lone tree | drought, water crisis, heat |
| `12-Environment/env_smog-city_01.jpg` | smog-covered city road, people in masks | air pollution, AQI, winter smog |
| `12-Environment/env_plastic-river_01.jpg` | river ghat choked with plastic bottles and bags, heron, temple | plastic pollution, river cleaning, Ganga/Yamuna |
| `13-Aam-Aadmi-Samaj/samaj_chaupal-banyan_01.jpg` | village chaupal under a banyan tree, people on charpais | community, village issues, samvaad |
| `13-Aam-Aadmi-Samaj/samaj_megaphone-awaaz_01.jpg` | young man with megaphone speaking to a crowd (fictional AI person) | public voice, protest, social cause (not tied to any party) |

| `02-Agra/agra_taj-security-gate-sunset_01.jpg` | AI: red-sandstone Taj gate, yellow police barricades, guard from behind, car, Taj dome at sunset | Taj security, Agra police, tourism (small car badge, not readable) |
| `02-Agra/agra_taj-fog-mist_01_photo.jpg` | Taj Mahal dome in thick fog, water channel, no faces (looks like a real photo) | Agra cold/fog, winter, tourism; check copyright |
| `02-Agra/agra_taj-fog-tourists_01_photo_realface.jpg` | Taj in fog, tourists in front, woman with mask holding child (real photo, faces) | AVOID: real faces; reference only |
| `02-Agra/agra_yamuna-rescue-boats_01_pressphoto.jpg` | divers on orange rescue boats in a river (newspaper-style photo) | AVOID: press photo; ask for an AI version for Yamuna searches |
| `11-Generic/edu_medical-college-corridor_01_photo_realface.jpg` | students in white coats with bags walking down a college corridor, one face visible (real photo) | caution: one real face; use only cropped/blurred |

| `11-Generic/world_earthquake-cracked-road_01.jpg` | AI: cracked coastal road, palm trees, houses, sea (California style) | earthquake, natural disaster abroad, road damage |
| `09-Sports/sports_chess-fallen-king_01.jpg` | AI: fallen white king among black pieces, spotlight | chess, defeat/upset, Gukesh, "game over" |
| `09-Sports/sports_chess-fallen-king_02_crop.jpg` | AI: fallen white king on checkered board, light beam (Gemini mark cropped out) | chess, defeat, strategy |
| `11-Generic/highway_night-police-barricade-ambulance_01.jpg` | AI: highway at night, yellow barricades, police car lights, ambulance | road accidents, highway crashes, police checks |
| `09-Sports/sports_badminton-court-empty_01.jpg` | AI: empty indoor badminton court, net, stadium lights | badminton tournaments, Syed Modi, sports news |

Still wanted: `aam-aadmi_kitchen-mehngai_01.jpg`.

## CC photos from Wikimedia Commons (landscape 1920px, `_cc`) — credit required on screen/description

| File | Shows | Credit (license) |
|---|---|---|
| `15-Courts-Exams/uppsc_campus-memorial-wall-prayagraj_01_cc.jpg` | UPPSC campus, Prayagraj: black memorial wall with "उत्तर प्रदेश लोक सेवा आयोग", Ashoka pillar | Gautam Yadav Nadi, CC BY-SA 4.0 |
| `15-Courts-Exams/court_supreme-court-dome_01_cc.jpg` | Supreme Court of India dome, close, with tricolour | Subhashish Panigrahi, CC BY-SA 4.0 |
| `15-Courts-Exams/court_supreme-court-lawn-front_02_cc.jpg` | Supreme Court front with lawn and trees (two people far, backs) | Subhashish Panigrahi, CC BY-SA 4.0 |
| `15-Courts-Exams/court_supreme-court-dusk-parking_03_cc.jpg` | Supreme Court at dusk, cars in front | Pin, CC BY-SA 4.0 |
| `01-UP-Politics/up_lucknow-vidhan-bhawan-night-lights_01_cc.jpg` | Lucknow Vidhan Bhawan lit in tricolour lights at night, traffic | Mohammad Azahar, CC BY-SA 4.0 |
| `11-Generic/prayagraj_sangam-boats-dusk_01_cc.jpg` | Prayagraj Sangam, boats on river at dusk | Rangan Datta Wiki, CC BY-SA 4.0 |
| `11-Generic/prayagraj_sangam-ghat-children-misty_02_cc.jpg` | Sangam ghat, misty morning, children on bank (small, far) | Pradum Shukla, CC BY 4.0 |
| `11-Generic/prayagraj_sangam-sunset_03_cc.jpg` | Sangam sunset, bird and boat silhouette | Clickmaster21, CC BY 4.0 |
| `15-Courts-Exams/uppsc_gate-protest-crowd_01_pressphoto.jpg` | UPPSC gate Prayagraj ("उ0 प्र0 लोक सेवा आयोग प्रयागराज"), big student crowd, arms raised (user-supplied, looks like PTI press photo; faces visible) | user decides copyright; crop/mirror, blur close faces |
| `15-Courts-Exams/uppsc_livelaw-yogi-one-judge-headline_01_screenshot_realface.png` | LiveLaw article screenshot (1 Dec 2026): headline "One Judge Says Something, Another Overturns", CM Yogi at podium, caption | "जजों में टकराव" section as newspaper-cutting GFX; credit "स्रोत: LiveLaw" |
| `15-Courts-Exams/uppsc_outlook-headless-chicken-headline_01_screenshot.png` | Outlook headline screenshot (4 Dec 2026): "Like A Headless Chicken: Aspirants Face Uncertainty Ahead Of UP PCS-2026 Prelims" + standfirst | "आंदोलन" section, "बिना सिर की मुर्गी" quote; credit "स्रोत: Outlook" |
| `15-Courts-Exams/court_lucknow-bench-oudh-bar-illustration_01_livelaw.jpg` | LiveLaw article screenshot (2 Sep 2026): illustrated Oudh Bar Association building, HC Lucknow, with phone/Reels icon and LiveLaw logo | reference only |
| `15-Courts-Exams/court_lucknow-bench-oudh-bar-illustration_02_crop.jpg` | crop of the same illustration: building facade "अवध बार एसोसिएशन, हाई कोर्ट लखनऊ" (no phone, no logo), 552x330, small | Lucknow bench mentions; slow zoom; credit "चित्र: LiveLaw" |

Credit line format: "Photo: <name> / Wikimedia Commons, <license>". Not kept: a UPPSC campus selfie (private person's face).

## videos/ (b-roll clips, 9:16 unless noted)
| file | what | use |
|---|---|---|
| `videos/india_parliament-drone-golden_ai_01.mp4` | Gemini AI: drone shot of a circular parliament building at golden hour (watermark cropped) | Parliament, Lok Sabha, bills, politics |
| `videos/sports_cricket-test-batsman_ai_01.mp4` | Gemini AI: Test batsman in whites playing a drive, stadium (no face) | cricket, Test matches |
| `videos/delhi_smog-road-scooter_ai_01.mp4` | Gemini AI: Delhi road in smog, scooter rider from behind (plate + watermark cropped) | Delhi AQI, pollution, winter smog |
| `videos/rail_train-fog-platform_ai_01.mp4` | Gemini AI: train arriving at a foggy platform at dawn, people in shawls from behind (watermark cropped) | fog, trains cancelled/late, winter, railways |
| `videos/edu_exam-hall-students_ai_01.mp4` | Gemini AI: exam hall, students writing, invigilator walking (watermark cropped) | UPPSC/PCS, exams, recruitment, results |
| `videos/police_night-patrol-jeep-street_ai_01_plate-visible.mp4` | Gemini AI: police jeep with blue-red lights on a wet old-city market street at night (watermark cropped; AI number plate visible at the end, use first ~7 s or blur) | police patrol, night crime, murder, law and order |
| `videos/court_gavel-desk-files_ai_01.mp4` | Gemini AI: wooden gavel striking a sound block next to legal files, warm light (watermark cropped) | court, High Court verdicts, results cancelled, acquittal |
| `videos/brand_logo-intro-mic-sparks_ai_01.mp4 (PURANA logo v1, 17 Dec se use nahi)` | OUR BRAND INTRO (user ne diya, 2 Dec): sparks, mic, Cockroach Biceps logo reveal, 10 s (Gemini watermark removed). 4x fast 2.5 s version + sound: `brand/intro_fast.mp4` / `brand/intro_fast.wav` | Reel ki shuruat: spec `"brand_intro": {"video": "../brand/intro_fast.mp4", "dur": 2.5}` + mixer `INTRO_AUDIO=brand/intro_fast.wav` |

Free stock b-roll: Mixkit (https://mixkit.co/free-stock-video/<topic>/, clips at assets.mixkit.co, no key, free licence, no credit needed). Card field: `"video": "vid/x.mp4"` (plays inside the picture frame, loops).
| `videos/market_ticker-grid-green-red_stock_01.mp4` | Mixkit stock: 3D grid of green/red market bars rising and falling (no numbers, landscape) | Sensex/Nifty, market, RBI, rupee, any finance |
| `videos/housing_construction-frame-worker_stock_01.mp4` | Mixkit stock: wooden house frame, worker on a ladder, from behind (landscape) | home loan, EMI, real estate, housing schemes |
| `videos/sports_chess-players-board_stock_01.mp4` | Mixkit stock: two players at a chess board with a clock, library room (fictional people, landscape) | chess, Gukesh, World Championship |
| `videos/politics_amarinder-congress-presser_inc_01_realface.mp4` | Real clip (user ne diya, 4 Dec): Capt. Amarinder Singh at a Congress press conference after rejoining, hand-symbol backdrop; their headline and logo cropped out, muted, 39 s, 720x800 | Amarinder / Congress news. **Credit required on screen:** card `"image_tag": "वीडियो: Indian National Congress"` |
| `videos/business_rbi-building-flag_ai_01.mp4` | Gemini AI (user ne diya, 4 Dec): RBI-style stone building with big tricolour on top, slow push-in, 7 s, 9:16 (Gemini sparkle removed, muted) | RBI policy, repo rate, banking, rupee, government finance |
| `videos/loan_house-keys-agreement-calculator_ai_01.mp4` | Gemini AI (user ne diya, 4 Dec): hand holding house keys over a "HOME LOAN AGREEMENT" with calculator and pen, 10 s, 9:16 (sparkle removed, muted) | home loan, EMI, interest rates, real estate, housing |
| `videos/edu_coaching-lodge-street-night_ai_01.mp4` (+ `_16x9.mp4`) | Gemini AI (user ne diya, 5 Dec): coaching/lodge market lane at dusk, students with backpacks from behind, chai stall steam, Hindi shop boards, 10 s; 9:16 = centre crop, 16:9 = full frame (sparkle cropped, muted) | UPPSC/PCS aspirants, Prayagraj/Lucknow coaching hubs, students, exams, hostels |
| `videos/court_highcourt-dome-tricolour-drone_ai_01.mp4` (+ `_16x9.mp4`) | Gemini AI (user ne diya, 5 Dec, file name "court_lucknow"): Indo-Saracenic court building with central dome and tricolour, slow drone push-in, morning light, 10 s (sparkle cropped, muted). AI building, not the real Lucknow bench: label "सांकेतिक (AI)" | High Court verdicts, Lucknow bench, Allahabad HC, results cancelled, petitions |

## 15-Courts-Exams photos added 5 Dec (user ne diye)
| file | what | use |
|---|---|---|
| `15-Courts-Exams/court_allahabad-hc-prayagraj-front_01_photo.jpg` | Allahabad High Court, Prayagraj: front view with dome, gardens and gate, cloudy sky (real photo, 1200x705, source unknown) | Allahabad HC verdicts, UPPSC cases; check copyright, credit if source known |
| `15-Courts-Exams/court_madras-hc-chennai-aerial_01_photo.jpg` | **Madras High Court, Chennai** (NOT a UP court): red Indo-Saracenic campus, aerial with city and port (real photo, 1920x1080, source unknown) | only for Madras HC / Tamil Nadu news; never as Allahabad/Lucknow; check copyright |
| `15-Courts-Exams/edu_coaching-street-banners-crowd_01_ai_numbers-visible.jpg` | AI (user ne bataya, 5 Dec): crowded coaching-hub lane, hanging IAS/PG banners, many students, haze (fictional people) | UPPSC/IAS aspirants, coaching hubs, Prayagraj/Mukherjee Nagar style lanes. Banners par phone numbers dikhte hain: blur karein (kisi asli number se mel kha sakte hain) |
| `15-Courts-Exams/edu_coaching-area-students-rain_01_ai_brand-logo.jpg` | AI (user ne bataya, 5 Dec): students with backpacks on a wet coaching-area road, auto-rickshaw, coaching boards (fictional people) | students, coaching, NEET/exam news. Boards/T-shirts par asli institute jaise naam ("Vidyapeeth", "GATE") aur numbers dikhte hain: blur ya crop karein |
| `11-Generic/edu_students-chai-tapri-dusk_01_ai.jpg` | AI (user ne bataya, 5 Dec): four students laughing with chai at "राजू की टपरी" stall at dusk, busy street (fictional people) | aspirant life, coaching hubs, youth, students' mood, explainers (label "सांकेतिक (AI)") |
