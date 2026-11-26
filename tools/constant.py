COUNTRY_ALIASES = {
    # North America 北美洲
    "usa": "US",
    "u.s.a": "US",
    "u.s.a.": "US",
    "us": "US",
    "u.s.": "US",
    "united states": "US",
    "united states of america": "US",
    "america": "US",
    "canada": "CA",
    "ca": "CA",
    "mexico": "MX",

    # Europe 欧洲
    "uk": "GB",
    "u.k.": "GB",
    "united kingdom": "GB",
    "great britain": "GB",
    "britain": "GB",
    "gb": "GB",
    "england": "GB",
    "scotland": "GB",
    "wales": "GB",
    "northern ireland": "GB",
    "ireland": "IE",
    "republic of ireland": "IE",
    "france": "FR",
    "germany": "DE",
    "deutschland": "DE",
    "italy": "IT",
    "spain": "ES",
    "portugal": "PT",
    "switzerland": "CH",
    "austria": "AT",
    "netherlands": "NL",
    "holland": "NL",
    "the netherlands": "NL",
    "belgium": "BE",
    "luxembourg": "LU",
    "norway": "NO",
    "sweden": "SE",
    "finland": "FI",
    "denmark": "DK",
    "iceland": "IS",
    "greece": "GR",
    "poland": "PL",
    "czech republic": "CZ",
    "czechia": "CZ",
    "hungary": "HU",
    "croatia": "HR",
    "romania": "RO",
    "bulgaria": "BG",
    "slovakia": "SK",
    "slovenia": "SI",
    "estonia": "EE",
    "latvia": "LV",
    "lithuania": "LT",
    "malta": "MT",
    "cyprus": "CY",
    "ukraine": "UA",
    "russia": "RU",
    "russian federation": "RU",

    # Asia 亚洲
    "china": "CN",
    "prc": "CN",
    "p.r.c.": "CN",
    "people's republic of china": "CN",
    "japan": "JP",
    "south korea": "KR",
    "korea republic": "KR",
    "republic of korea": "KR",
    "north korea": "KP",
    "dprk": "KP",
    "india": "IN",
    "thailand": "TH",
    "singapore": "SG",
    "malaysia": "MY",
    "indonesia": "ID",
    "vietnam": "VN",
    "viet nam": "VN",
    "philippines": "PH",
    "the philippines": "PH",
    "cambodia": "KH",
    "laos": "LA",
    "lao people's democratic republic": "LA",
    "myanmar": "MM",
    "burma": "MM",
    "nepal": "NP",
    "bhutan": "BT",
    "bangladesh": "BD",
    "pakistan": "PK",
    "sri lanka": "LK",
    "maldives": "MV",
    "mongolia": "MN",
    "kazakhstan": "KZ",
    "uzbekistan": "UZ",

    # Middle East 中东
    "uae": "AE",
    "u.a.e.": "AE",
    "united arab emirates": "AE",
    "saudi arabia": "SA",
    "qatar": "QA",
    "oman": "OM",
    "kuwait": "KW",
    "bahrain": "BH",
    "turkey": "TR",
    "turkiye": "TR",
    "türkiye": "TR",
    "israel": "IL",
    "jordan": "JO",
    "iran": "IR",
    "iraq": "IQ",
    "lebanon": "LB",

    # Oceania 大洋洲
    "australia": "AU",
    "aus": "AU",
    "new zealand": "NZ",
    "nz": "NZ",
    "fiji": "FJ",
    "samoa": "WS",

    # South America 南美洲
    "brazil": "BR",
    "brasil": "BR",
    "argentina": "AR",
    "chile": "CL",
    "peru": "PE",
    "colombia": "CO",
    "ecuador": "EC",
    "bolivia": "BO",
    "uruguay": "UY",
    "paraguay": "PY",
    "venezuela": "VE",

    # Africa 非洲
    "south africa": "ZA",
    "egypt": "EG",
    "morocco": "MA",
    "kenya": "KE",
    "tanzania": "TZ",
    "tunisia": "TN",
    "ethiopia": "ET",
    "uganda": "UG",
    "madagascar": "MG",
    "mauritius": "MU",
    "seychelles": "SC",
    "nigeria": "NG",
    "ghana": "GH",
}

COUNTRY_MAIN_AIRPORT = {
    # North America 北美洲
    "US": "IAD",  # Washington D.C. 华盛顿
    "CA": "YOW",  # Ottawa 渥太华
    "MX": "MEX",  # Mexico City 墨西哥城

    # Europe 欧洲
    "GB": "LHR",  # London 伦敦
    "IE": "DUB",  # Dublin 都柏林
    "FR": "CDG",  # Paris 巴黎
    "DE": "BER",  # Berlin 柏林
    "IT": "FCO",  # Rome 罗马
    "ES": "MAD",  # Madrid 马德里
    "PT": "LIS",  # Lisbon 里斯本
    "CH": "BRN",  # Bern 伯尔尼
    "AT": "VIE",  # Vienna 维也纳
    "NL": "AMS",  # Amsterdam 阿姆斯特丹
    "BE": "BRU",  # Brussels 布鲁塞尔
    "LU": "LUX",  # Luxembourg 卢森堡
    "NO": "OSL",  # Oslo 
    "SE": "ARN",  # Stockholm 斯德哥尔摩
    "FI": "HEL",  # Helsinki 赫尔辛基
    "DK": "CPH",  # Copenhagen 哥本哈根
    "IS": "KEF",  # Reykjavik 雷克雅未克
    "GR": "ATH",  # Athens 雅典
    "PL": "WAW",  # Warsaw 华沙
    "CZ": "PRG",  # Prague 布拉格
    "HU": "BUD",  # Budapest 布达佩斯
    "HR": "ZAG",  # Zagreb 萨格勒布
    "RO": "OTP",  # Bucharest 布加勒斯特
    "BG": "SOF",  # Sofia 索菲亚
    "SK": "BTS",  # Bratislava 布拉迪斯拉发
    "SI": "LJU",  # Ljubljana 卢布尔雅那奥斯陆
    "EE": "TLL",  # Tallinn 塔林
    "LV": "RIX",  # Riga 里加
    "LT": "VNO",  # Vilnius 维尔纽斯
    "MT": "MLA",  # Valletta 瓦莱塔
    "CY": "LCA",  # Larnaca 拉纳卡，服务尼科西亚
    "UA": "KBP",  # Kyiv 基辅
    "RU": "SVO",  # Moscow 莫斯科

    # Asia 亚洲
    "CN": "PEK",  # Beijing 北京
    "JP": "HND",  # Tokyo 东京
    "KR": "ICN",  # Seoul 首尔
    "KP": "FNJ",  # Pyongyang 平壤
    "IN": "DEL",  # New Delhi 新德里
    "TH": "BKK",  # Bangkok 曼谷
    "SG": "SIN",  # Singapore 新加坡
    "MY": "KUL",  # Kuala Lumpur 吉隆坡
    "ID": "CGK",  # Jakarta 雅加达
    "VN": "HAN",  # Hanoi 河内
    "PH": "MNL",  # Manila 马尼拉
    "KH": "KTI",  # Phnom Penh 金边
    "LA": "VTE",  # Vientiane 万象
    "MM": "NYT",  # Naypyidaw 内比都
    "NP": "KTM",  # Kathmandu 加德满都
    "BT": "PBH",  # Paro 帕罗，服务廷布
    "BD": "DAC",  # Dhaka 达卡
    "PK": "ISB",  # Islamabad 伊斯兰堡
    "LK": "CMB",  # Colombo 科伦坡地区
    "MV": "MLE",  # Male 马累
    "MN": "UBN",  # Ulaanbaatar 乌兰巴托
    "KZ": "NQZ",  # Astana 阿斯塔纳
    "UZ": "TAS",  # Tashkent 塔什干

    # Middle East 中东
    "AE": "AUH",  # Abu Dhabi 阿布扎比
    "SA": "RUH",  # Riyadh 利雅得
    "QA": "DOH",  # Doha 多哈
    "OM": "MCT",  # Muscat 马斯喀特
    "KW": "KWI",  # Kuwait City 科威特城
    "BH": "BAH",  # Manama 麦纳麦
    "TR": "ESB",  # Ankara 安卡拉
    "IL": "TLV",  # Ben Gurion Airport 本古里安机场
    "JO": "AMM",  # Amman 安曼
    "IR": "IKA",  # Tehran 德黑兰
    "IQ": "BGW",  # Baghdad 巴格达
    "LB": "BEY",  # Beirut 贝鲁特

    # Oceania 大洋洲
    "AU": "CBR",  # Canberra 堪培拉
    "NZ": "WLG",  # Wellington 惠灵顿
    "FJ": "SUV",  # Suva 苏瓦
    "WS": "APW",  # Apia 阿皮亚

    # South America 南美洲
    "BR": "BSB",  # Brasilia 巴西利亚
    "AR": "EZE",  # Buenos Aires 布宜诺斯艾利斯
    "CL": "SCL",  # Santiago 圣地亚哥
    "PE": "LIM",  # Lima 利马
    "CO": "BOG",  # Bogota 波哥大
    "EC": "UIO",  # Quito 基多
    "BO": "SRE",  # Sucre 苏克雷
    "UY": "MVD",  # Montevideo 蒙得维的亚
    "PY": "ASU",  # Asuncion 亚松森
    "VE": "CCS",  # Caracas 加拉加斯

    # Africa 非洲
    "ZA": "JNB",  # Johannesburg，服务行政首都比勒陀利亚
    "EG": "CAI",  # Cairo 开罗
    "MA": "RBA",  # Rabat 拉巴特
    "KE": "NBO",  # Nairobi 内罗毕
    "TZ": "DOD",  # Dodoma 多多马
    "TN": "TUN",  # Tunis 突尼斯
    "ET": "ADD",  # Addis Ababa 亚的斯亚贝巴
    "UG": "EBB",  # Entebbe 恩德培，服务坎帕拉
    "MG": "TNR",  # Antananarivo 塔那那利佛
    "MU": "MRU",  # Port Louis 路易港地区
    "SC": "SEZ",  # Victoria 维多利亚
    "NG": "ABV",  # Abuja 阿布贾
    "GH": "ACC",  # Accra 阿克拉
}

CITY_MAIN_AIRPORT = {
    # ==========================================
    # North America 北美洲
    # ==========================================

    # United States 美国
    "new york": "JFK",
    "new york city": "JFK",
    "nyc": "JFK",
    "los angeles": "LAX",
    "san francisco": "SFO",
    "chicago": "ORD",
    "washington": "IAD",
    "washington dc": "IAD",
    "washington d.c.": "IAD",
    "boston": "BOS",
    "miami": "MIA",
    "orlando": "MCO",
    "las vegas": "LAS",
    "seattle": "SEA",
    "houston": "IAH",
    "dallas": "DFW",
    "atlanta": "ATL",
    "denver": "DEN",
    "philadelphia": "PHL",
    "san diego": "SAN",
    "phoenix": "PHX",
    "detroit": "DTW",
    "minneapolis": "MSP",
    "salt lake city": "SLC",
    "portland": "PDX",
    "austin": "AUS",
    "new orleans": "MSY",
    "honolulu": "HNL",
    "hawaii": "HNL",
    "anchorage": "ANC",
    "fairbanks": "FAI",
    "nashville": "BNA",
    "charlotte": "CLT",
    "tampa": "TPA",
    "sacramento": "SMF",
    "san jose california": "SJC",
    "pittsburgh": "PIT",
    "baltimore": "BWI",
    "buffalo": "BUF",
    "cleveland": "CLE",
    "cincinnati": "CVG",
    "kansas city": "MCI",
    "st louis": "STL",

    # Canada 加拿大
    "toronto": "YYZ",
    "vancouver": "YVR",
    "montreal": "YUL",
    "montréal": "YUL",
    "ottawa": "YOW",
    "calgary": "YYC",
    "edmonton": "YEG",
    "quebec city": "YQB",
    "halifax": "YHZ",
    "winnipeg": "YWG",
    "victoria canada": "YYJ",
    "banff": "YYC",
    "whistler": "YVR",
    "yellowknife": "YZF",
    "whitehorse": "YXY",

    # Mexico 墨西哥
    "mexico city": "MEX",
    "cancun": "CUN",
    "cancún": "CUN",
    "guadalajara": "GDL",
    "monterrey": "MTY",
    "tijuana": "TIJ",
    "puerto vallarta": "PVR",
    "los cabos": "SJD",
    "cabo san lucas": "SJD",
    "oaxaca": "OAX",
    "merida": "MID",
    "tulum": "TQO",

    # ==========================================
    # Europe 欧洲
    # ==========================================

    # United Kingdom 英国
    "london": "LHR",
    "manchester": "MAN",
    "edinburgh": "EDI",
    "glasgow": "GLA",
    "birmingham": "BHX",
    "liverpool": "LPL",
    "bristol": "BRS",
    "belfast": "BFS",
    "newcastle": "NCL",
    "cardiff": "CWL",
    "leeds": "LBA",
    "aberdeen": "ABZ",
    "inverness": "INV",
    "southampton": "SOU",
    "nottingham": "EMA",
    "oxford": "LHR",
    "cambridge": "STN",
    "bath": "BRS",
    "brighton": "LGW",
    "york": "LBA",

    # Ireland 爱尔兰
    "dublin": "DUB",
    "cork": "ORK",
    "shannon": "SNN",
    "galway": "SNN",
    "limerick": "SNN",
    "killarney": "KIR",
    "kerry": "KIR",
    "donegal": "CFN",
    "knock": "NOC",

    # France 法国
    "paris": "CDG",
    "nice": "NCE",
    "lyon": "LYS",
    "marseille": "MRS",
    "bordeaux": "BOD",
    "toulouse": "TLS",
    "nantes": "NTE",
    "strasbourg": "SXB",
    "lille": "LIL",
    "montpellier": "MPL",
    "rennes": "RNS",
    "biarritz": "BIQ",
    "cannes": "NCE",
    "avignon": "MRS",
    "chamonix": "GVA",
    "ajaccio": "AJA",
    "bastia": "BIA",

    # Germany 德国
    "berlin": "BER",
    "frankfurt": "FRA",
    "frankfurt am main": "FRA",
    "munich": "MUC",
    "münchen": "MUC",
    "hamburg": "HAM",
    "dusseldorf": "DUS",
    "düsseldorf": "DUS",
    "cologne": "CGN",
    "koln": "CGN",
    "köln": "CGN",
    "stuttgart": "STR",
    "hanover": "HAJ",
    "hannover": "HAJ",
    "nuremberg": "NUE",
    "dresden": "DRS",
    "leipzig": "LEJ",
    "bremen": "BRE",
    "dortmund": "DTM",
    "heidelberg": "FRA",

    # Italy 意大利
    "rome": "FCO",
    "roma": "FCO",
    "milan": "MXP",
    "milano": "MXP",
    "venice": "VCE",
    "venezia": "VCE",
    "florence": "FLR",
    "firenze": "FLR",
    "naples": "NAP",
    "napoli": "NAP",
    "bologna": "BLQ",
    "turin": "TRN",
    "torino": "TRN",
    "pisa": "PSA",
    "palermo": "PMO",
    "catania": "CTA",
    "verona": "VRN",
    "genoa": "GOA",
    "bari": "BRI",
    "cagliari": "CAG",
    "olbia": "OLB",
    "amalfi": "NAP",
    "sorrento": "NAP",
    "lake como": "MXP",
    "cinque terre": "PSA",

    # Spain 西班牙
    "madrid": "MAD",
    "barcelona": "BCN",
    "valencia": "VLC",
    "seville": "SVQ",
    "sevilla": "SVQ",
    "malaga": "AGP",
    "málaga": "AGP",
    "granada": "GRX",
    "alicante": "ALC",
    "bilbao": "BIO",
    "ibiza": "IBZ",
    "mallorca": "PMI",
    "majorca": "PMI",
    "palma": "PMI",
    "palma de mallorca": "PMI",
    "tenerife": "TFS",
    "gran canaria": "LPA",
    "lanzarote": "ACE",
    "santiago de compostela": "SCQ",
    "san sebastian": "EAS",
    "zaragoza": "ZAZ",
    "menorca": "MAH",

    # Portugal 葡萄牙
    "lisbon": "LIS",
    "lisboa": "LIS",
    "porto": "OPO",
    "faro": "FAO",
    "madeira": "FNC",
    "funchal": "FNC",
    "ponta delgada": "PDL",
    "azores": "PDL",
    "sintra": "LIS",
    "algarve": "FAO",

    # Switzerland 瑞士
    "zurich": "ZRH",
    "zürich": "ZRH",
    "geneva": "GVA",
    "genève": "GVA",
    "basel": "BSL",
    "bern": "BRN",
    "lausanne": "GVA",
    "lucerne": "ZRH",
    "luzern": "ZRH",
    "interlaken": "ZRH",
    "grindelwald": "ZRH",
    "zermatt": "GVA",
    "st moritz": "ZRH",
    "lugano": "MXP",

    # Austria 奥地利
    "vienna": "VIE",
    "wien": "VIE",
    "salzburg": "SZG",
    "innsbruck": "INN",
    "graz": "GRZ",
    "linz": "LNZ",
    "klagenfurt": "KLU",
    "hallstatt": "SZG",

    # Netherlands 荷兰
    "amsterdam": "AMS",
    "rotterdam": "RTM",
    "eindhoven": "EIN",
    "the hague": "RTM",
    "utrecht": "AMS",
    "maastricht": "MST",
    "groningen": "GRQ",

    # Belgium 比利时
    "brussels": "BRU",
    "antwerp": "ANR",
    "bruges": "BRU",
    "ghent": "BRU",
    "liege": "LGG",
    "charleroi": "CRL",

    # Luxembourg 卢森堡
    "luxembourg": "LUX",
    "luxembourg city": "LUX",

    # Norway 挪威
    "oslo": "OSL",
    "bergen": "BGO",
    "tromso": "TOS",
    "tromsø": "TOS",
    "stavanger": "SVG",
    "trondheim": "TRD",
    "alesund": "AES",
    "ålesund": "AES",
    "bodo": "BOO",
    "bodø": "BOO",
    "lofoten": "LKN",
    "svolvaer": "SVJ",
    "longyearbyen": "LYR",
    "svalbard": "LYR",
    "alta": "ALF",

    # Sweden 瑞典
    "stockholm": "ARN",
    "gothenburg": "GOT",
    "malmo": "MMX",
    "malmö": "MMX",
    "kiruna": "KRN",
    "umea": "UME",
    "lulea": "LLA",
    "visby": "VBY",

    # Finland 芬兰
    "helsinki": "HEL",
    "rovaniemi": "RVN",
    "tampere": "TMP",
    "turku": "TKU",
    "oulu": "OUL",
    "ivalo": "IVL",
    "kittila": "KTT",
    "kittilä": "KTT",
    "lapland finland": "RVN",

    # Denmark 丹麦
    "copenhagen": "CPH",
    "aarhus": "AAR",
    "aalborg": "AAL",
    "billund": "BLL",
    "odense": "CPH",

    # Iceland 冰岛
    "reykjavik": "KEF",
    "reykjavík": "KEF",
    "keflavik": "KEF",
    "akureyri": "AEY",
    "egilsstadir": "EGS",
    "isafjordur": "IFJ",
    "vik": "KEF",

    # Greece 希腊
    "athens": "ATH",
    "thessaloniki": "SKG",
    "santorini": "JTR",
    "mykonos": "JMK",
    "crete": "HER",
    "heraklion": "HER",
    "chania": "CHQ",
    "rhodes": "RHO",
    "corfu": "CFU",
    "zakynthos": "ZTH",
    "kos": "KGS",
    "kefalonia": "EFL",
    "milos": "MLO",
    "naxos": "JNX",
    "paros": "PAS",

    # Poland 波兰
    "warsaw": "WAW",
    "krakow": "KRK",
    "kraków": "KRK",
    "gdansk": "GDN",
    "gdańsk": "GDN",
    "wroclaw": "WRO",
    "wrocław": "WRO",
    "poznan": "POZ",
    "katowice": "KTW",
    "rzeszow": "RZE",
    "lodz": "LCJ",

    # Czech Republic 捷克
    "prague": "PRG",
    "praha": "PRG",
    "brno": "BRQ",
    "ostrava": "OSR",
    "karlovy vary": "KLV",
    "cesky krumlov": "PRG",

    # Hungary 匈牙利
    "budapest": "BUD",
    "debrecen": "DEB",

    # Croatia 克罗地亚
    "zagreb": "ZAG",
    "dubrovnik": "DBV",
    "split": "SPU",
    "zadar": "ZAD",
    "pula": "PUY",
    "rijeka": "RJK",
    "hvar": "SPU",
    "osijek": "OSI",

    # Romania 罗马尼亚
    "bucharest": "OTP",
    "cluj napoca": "CLJ",
    "cluj-napoca": "CLJ",
    "timisoara": "TSR",
    "iasi": "IAS",
    "sibiu": "SBZ",
    "brasov": "GHV",

    # Bulgaria 保加利亚
    "sofia": "SOF",
    "varna": "VAR",
    "burgas": "BOJ",
    "plovdiv": "PDV",

    # Slovakia 斯洛伐克
    "bratislava": "BTS",
    "kosice": "KSC",
    "poprad": "TAT",

    # Slovenia 斯洛文尼亚
    "ljubljana": "LJU",
    "bled": "LJU",
    "lake bled": "LJU",

    # Estonia 爱沙尼亚
    "tallinn": "TLL",
    "tartu": "TAY",

    # Latvia 拉脱维亚
    "riga": "RIX",

    # Lithuania 立陶宛
    "vilnius": "VNO",
    "kaunas": "KUN",
    "palanga": "PLQ",

    # Malta 马耳他
    "malta": "MLA",
    "valletta": "MLA",
    "sliema": "MLA",
    "gozo": "MLA",

    # Cyprus 塞浦路斯
    "larnaca": "LCA",
    "paphos": "PFO",
    "nicosia": "LCA",
    "limassol": "LCA",
    "ayia napa": "LCA",

    # Ukraine 乌克兰
    # IATA codes do not indicate current flight availability
    "kyiv": "KBP",
    "kiev": "KBP",
    "lviv": "LWO",
    "odesa": "ODS",
    "odessa": "ODS",
    "kharkiv": "HRK",
    "dnipro": "DNK",

    # Russia 俄罗斯
    "moscow": "SVO",
    "saint petersburg": "LED",
    "st petersburg": "LED",
    "st. petersburg": "LED",
    "kazan": "KZN",
    "sochi": "AER",
    "vladivostok": "VVO",
    "novosibirsk": "OVB",
    "yekaterinburg": "SVX",
    "irkutsk": "IKT",
    "kaliningrad": "KGD",
    "murmansk": "MMK",
    "krasnoyarsk": "KJA",
    "samara": "KUF",
    "ufa": "UFA",

    # ==========================================
    # Asia 亚洲
    # ==========================================

    # China 中国
    "beijing": "PEK",
    "peking": "PEK",
    "shanghai": "PVG",
    "guangzhou": "CAN",
    "shenzhen": "SZX",
    "chengdu": "TFU",
    "chongqing": "CKG",
    "hangzhou": "HGH",
    "nanjing": "NKG",
    "xian": "XIY",
    "xi'an": "XIY",
    "kunming": "KMG",
    "xiamen": "XMN",
    "qingdao": "TAO",
    "dalian": "DLC",
    "wuhan": "WUH",
    "changsha": "CSX",
    "zhengzhou": "CGO",
    "tianjin": "TSN",
    "harbin": "HRB",
    "shenyang": "SHE",
    "changchun": "CGQ",
    "jinan": "TNA",
    "fuzhou": "FOC",
    "ningbo": "NGB",
    "wenzhou": "WNZ",
    "hefei": "HFE",
    "nanchang": "KHN",
    "nanning": "NNG",
    "guiyang": "KWE",
    "guilin": "KWL",
    "sanya": "SYX",
    "haikou": "HAK",
    "lijiang": "LJG",
    "dali": "DLU",
    "lhasa": "LXA",
    "urumqi": "URC",
    "ürümqi": "URC",
    "kashgar": "KHG",
    "lanzhou": "LHW",
    "xining": "XNN",
    "yinchuan": "INC",
    "hohhot": "HET",
    "taiyuan": "TYN",
    "shijiazhuang": "SJW",
    "zhuhai": "ZUH",
    "wuxi": "WUX",
    "suzhou": "WUX",
    "changzhou": "CZX",
    "zhangjiajie": "DYG",
    "jiuzhaigou": "JZH",
    "shangri-la": "DIG",
    "huangshan": "TXN",
    "dunhuang": "DNH",
    "yiwu": "YIW",
    "hong kong": "HKG",
    "hongkong": "HKG",
    "macau": "MFM",
    "macao": "MFM",
    "taipei": "TPE",
    "kaohsiung": "KHH",
    "taichung": "RMQ",
    "tainan": "TNN",

    # Japan 日本
    "tokyo": "NRT",
    "osaka": "KIX",
    "kyoto": "KIX",
    "nara": "KIX",
    "kobe": "UKB",
    "nagoya": "NGO",
    "sapporo": "CTS",
    "hokkaido": "CTS",
    "hakodate": "HKD",
    "asahikawa": "AKJ",
    "fukuoka": "FUK",
    "okinawa": "OKA",
    "naha": "OKA",
    "hiroshima": "HIJ",
    "sendai": "SDJ",
    "nagasaki": "NGS",
    "kumamoto": "KMJ",
    "kagoshima": "KOJ",
    "kanazawa": "KMQ",
    "niigata": "KIJ",
    "shizuoka": "FSZ",
    "matsuyama": "MYJ",
    "takamatsu": "TAK",
    "oita": "OIT",
    "miyazaki": "KMI",
    "ishigaki": "ISG",
    "miyakojima": "MMY",
    "aomori": "AOJ",
    "akita": "AXT",
    "toyama": "TOY",
    "yokohama": "HND",
    "hakone": "HND",
    "niseko": "CTS",
    "otaru": "CTS",
    "furano": "AKJ",
    "beppu": "OIT",

    # South Korea 韩国
    "seoul": "ICN",
    "incheon": "ICN",
    "busan": "PUS",
    "jeju": "CJU",
    "jeju island": "CJU",
    "daegu": "TAE",
    "cheongju": "CJJ",
    "gwangju": "KWJ",
    "ulsan": "USN",
    "yeosu": "RSU",

    # North Korea 朝鲜
    "pyongyang": "FNJ",

    # India 印度
    "delhi": "DEL",
    "new delhi": "DEL",
    "mumbai": "BOM",
    "bombay": "BOM",
    "kolkata": "CCU",
    "calcutta": "CCU",
    "chennai": "MAA",
    "madras": "MAA",
    "bangalore": "BLR",
    "bengaluru": "BLR",
    "hyderabad": "HYD",
    "ahmedabad": "AMD",
    "pune": "PNQ",
    "jaipur": "JAI",
    "goa": "GOI",
    "kochi": "COK",
    "cochin": "COK",
    "lucknow": "LKO",
    "varanasi": "VNS",
    "amritsar": "ATQ",
    "agra": "AGR",
    "udaipur": "UDR",
    "jodhpur": "JDH",
    "chandigarh": "IXC",
    "srinagar": "SXR",
    "leh": "IXL",
    "guwahati": "GAU",
    "patna": "PAT",
    "bhubaneswar": "BBI",
    "trivandrum": "TRV",
    "thiruvananthapuram": "TRV",
    "madurai": "IXM",
    "coimbatore": "CJB",
    "visakhapatnam": "VTZ",

    # Thailand 泰国
    "bangkok": "BKK",
    "phuket": "HKT",
    "chiang mai": "CNX",
    "chiang rai": "CEI",
    "krabi": "KBV",
    "koh samui": "USM",
    "ko samui": "USM",
    "samui": "USM",
    "pattaya": "UTP",
    "hat yai": "HDY",
    "surat thani": "URT",
    "hua hin": "HHQ",
    "koh phangan": "USM",
    "koh tao": "USM",
    "pai": "CNX",
    "udon thani": "UTH",

    # Singapore 新加坡
    "singapore": "SIN",

    # Malaysia 马来西亚
    "kuala lumpur": "KUL",
    "penang": "PEN",
    "george town": "PEN",
    "langkawi": "LGK",
    "kota kinabalu": "BKI",
    "sabah": "BKI",
    "kuching": "KCH",
    "johor bahru": "JHB",
    "malacca": "MKZ",
    "melaka": "MKZ",
    "ipoh": "IPH",
    "miri": "MYY",
    "sandakan": "SDK",
    "tawau": "TWU",
    "semporna": "TWU",
    "kota bharu": "KBR",

    # Indonesia 印度尼西亚
    "jakarta": "CGK",
    "bali": "DPS",
    "denpasar": "DPS",
    "ubud": "DPS",
    "kuta": "DPS",
    "seminyak": "DPS",
    "canggu": "DPS",
    "surabaya": "SUB",
    "yogyakarta": "YIA",
    "jogjakarta": "YIA",
    "medan": "KNO",
    "lombok": "LOP",
    "makassar": "UPG",
    "labuan bajo": "LBJ",
    "komodo": "LBJ",
    "bandung": "KJT",
    "batam": "BTH",
    "semarang": "SRG",
    "manado": "MDC",
    "raja ampat": "SOQ",
    "sorong": "SOQ",

    # Vietnam 越南
    "hanoi": "HAN",
    "ho chi minh city": "SGN",
    "ho chi minh": "SGN",
    "saigon": "SGN",
    "da nang": "DAD",
    "danang": "DAD",
    "hoi an": "DAD",
    "nha trang": "CXR",
    "phu quoc": "PQC",
    "hue": "HUI",
    "da lat": "DLI",
    "dalat": "DLI",
    "hai phong": "HPH",
    "ha long": "VDO",
    "ha long bay": "VDO",
    "sapa": "HAN",
    "can tho": "VCA",
    "quy nhon": "UIH",

    # Philippines 菲律宾
    "manila": "MNL",
    "cebu": "CEB",
    "cebu city": "CEB",
    "boracay": "MPH",
    "caticlan": "MPH",
    "kalibo": "KLO",
    "davao": "DVO",
    "puerto princesa": "PPS",
    "palawan": "PPS",
    "el nido": "ENI",
    "coron": "USU",
    "bohol": "TAG",
    "panglao": "TAG",
    "siargao": "IAO",
    "clark": "CRK",
    "iloilo": "ILO",
    "bacolod": "BCD",

    # Cambodia 柬埔寨
    "phnom penh": "KTI",
    "siem reap": "SAI",
    "angkor wat": "SAI",
    "sihanoukville": "KOS",

    # Laos 老挝
    "vientiane": "VTE",
    "luang prabang": "LPQ",
    "pakse": "PKZ",
    "vang vieng": "VTE",

    # Myanmar 缅甸
    "yangon": "RGN",
    "rangoon": "RGN",
    "mandalay": "MDL",
    "naypyidaw": "NYT",
    "bagan": "NYU",
    "inle lake": "HEH",
    "heho": "HEH",

    # Nepal 尼泊尔
    "kathmandu": "KTM",
    "pokhara": "PKR",
    "lukla": "LUA",
    "bharatpur": "BHR",
    "lumbini": "BWA",

    # Bhutan 不丹
    "paro": "PBH",
    "thimphu": "PBH",
    "punakha": "PBH",

    # Bangladesh 孟加拉国
    "dhaka": "DAC",
    "chittagong": "CGP",
    "chattogram": "CGP",
    "sylhet": "ZYL",
    "cox's bazar": "CXB",

    # Pakistan 巴基斯坦
    "islamabad": "ISB",
    "karachi": "KHI",
    "lahore": "LHE",
    "peshawar": "PEW",
    "multan": "MUX",
    "sialkot": "SKT",
    "quetta": "UET",
    "skardu": "KDU",
    "gilgit": "GIL",

    # Sri Lanka 斯里兰卡
    "colombo": "CMB",
    "kandy": "CMB",
    "galle": "CMB",
    "negombo": "CMB",
    "sigiriya": "CMB",
    "ella": "CMB",
    "hambantota": "HRI",
    "jaffna": "JAF",

    # Maldives 马尔代夫
    "male": "MLE",
    "malé": "MLE",
    "maldives": "MLE",
    "maafushi": "MLE",
    "hulhumale": "MLE",
    "addu": "GAN",

    # Mongolia 蒙古
    "ulaanbaatar": "UBN",
    "ulan bator": "UBN",
    "khovd": "HVD",
    "murun": "MXV",

    # Kazakhstan 哈萨克斯坦
    "almaty": "ALA",
    "astana": "NQZ",
    "nur-sultan": "NQZ",
    "shymkent": "CIT",
    "aktau": "SCO",
    "atyrau": "GUW",
    "turkistan": "HSA",

    # Uzbekistan 乌兹别克斯坦
    "tashkent": "TAS",
    "samarkand": "SKD",
    "bukhara": "BHK",
    "urgench": "UGC",
    "khiva": "UGC",
    "namangan": "NMA",
    "fergana": "FEG",

    # ==========================================
    # Middle East 中东
    # ==========================================

    # United Arab Emirates 阿联酋
    "dubai": "DXB",
    "abu dhabi": "AUH",
    "sharjah": "SHJ",
    "ras al khaimah": "RKT",
    "al ain": "AAN",
    "fujairah": "FJR",

    # Saudi Arabia 沙特阿拉伯
    "riyadh": "RUH",
    "jeddah": "JED",
    "mecca": "JED",
    "makkah": "JED",
    "medina": "MED",
    "madinah": "MED",
    "dammam": "DMM",
    "al ula": "ULH",
    "alula": "ULH",
    "abha": "AHB",
    "tabuk": "TUU",

    # Qatar 卡塔尔
    "doha": "DOH",

    # Oman 阿曼
    "muscat": "MCT",
    "salalah": "SLL",
    "duqm": "DQM",

    # Kuwait 科威特
    "kuwait city": "KWI",
    "kuwait": "KWI",

    # Bahrain 巴林
    "manama": "BAH",
    "bahrain": "BAH",

    # Turkey 土耳其
    "istanbul": "IST",
    "ankara": "ESB",
    "antalya": "AYT",
    "izmir": "ADB",
    "bodrum": "BJV",
    "dalaman": "DLM",
    "fethiye": "DLM",
    "marmaris": "DLM",
    "cappadocia": "NAV",
    "goreme": "NAV",
    "göreme": "NAV",
    "nevsehir": "NAV",
    "kayseri": "ASR",
    "trabzon": "TZX",
    "pamukkale": "DNZ",
    "denizli": "DNZ",
    "konya": "KYA",
    "gaziantep": "GZT",

    # Israel 以色列
    "tel aviv": "TLV",
    "jerusalem": "TLV",
    "haifa": "HFA",
    "eilat": "ETM",

    # Jordan 约旦
    "amman": "AMM",
    "aqaba": "AQJ",
    "petra": "AQJ",
    "wadi rum": "AQJ",

    # Iran 伊朗
    "tehran": "IKA",
    "shiraz": "SYZ",
    "isfahan": "IFN",
    "mashhad": "MHD",
    "tabriz": "TBZ",
    "kish": "KIH",
    "yazd": "AZD",

    # Iraq 伊拉克
    "baghdad": "BGW",
    "erbil": "EBL",
    "basra": "BSR",
    "najaf": "NJF",
    "sulaymaniyah": "ISU",

    # Lebanon 黎巴嫩
    "beirut": "BEY",
    "byblos": "BEY",
    "baalbek": "BEY",

    # ==========================================
    # Oceania 大洋洲
    # ==========================================

    # Australia 澳大利亚
    "sydney": "SYD",
    "melbourne": "MEL",
    "brisbane": "BNE",
    "perth": "PER",
    "adelaide": "ADL",
    "canberra": "CBR",
    "gold coast": "OOL",
    "cairns": "CNS",
    "darwin": "DRW",
    "hobart": "HBA",
    "tasmania": "HBA",
    "launceston": "LST",
    "alice springs": "ASP",
    "uluru": "AYQ",
    "ayers rock": "AYQ",
    "sunshine coast": "MCY",
    "hamilton island": "HTI",
    "whitsundays": "HTI",
    "broome": "BME",
    "townsville": "TSV",
    "byron bay": "BNK",

    # New Zealand 新西兰
    "auckland": "AKL",
    "wellington": "WLG",
    "christchurch": "CHC",
    "queenstown": "ZQN",
    "dunedin": "DUD",
    "rotorua": "ROT",
    "hamilton new zealand": "HLZ",
    "nelson": "NSN",
    "napier": "NPE",
    "tauranga": "TRG",
    "taupo": "TUO",
    "wanaka": "ZQN",
    "tekapo": "CHC",
    "lake tekapo": "CHC",
    "milford sound": "ZQN",
    "invercargill": "IVC",

    # Fiji 斐济
    "nadi": "NAN",
    "suva": "SUV",
    "fiji": "NAN",
    "savusavu": "SVU",
    "taveuni": "TVU",

    # Samoa 萨摩亚
    "apia": "APW",
    "samoa": "APW",

    # ==========================================
    # South America 南美洲
    # ==========================================

    # Brazil 巴西
    "sao paulo": "GRU",
    "são paulo": "GRU",
    "rio de janeiro": "GIG",
    "rio": "GIG",
    "brasilia": "BSB",
    "brasília": "BSB",
    "salvador": "SSA",
    "recife": "REC",
    "fortaleza": "FOR",
    "belo horizonte": "CNF",
    "curitiba": "CWB",
    "porto alegre": "POA",
    "manaus": "MAO",
    "florianopolis": "FLN",
    "foz do iguacu": "IGU",
    "iguazu falls brazil": "IGU",
    "belem": "BEL",
    "natal": "NAT",
    "fernando de noronha": "FEN",
    "campinas": "VCP",
    "maceio": "MCZ",

    # Argentina 阿根廷
    "buenos aires": "EZE",
    "cordoba argentina": "COR",
    "mendoza": "MDZ",
    "bariloche": "BRC",
    "ushuaia": "USH",
    "el calafate": "FTE",
    "salta": "SLA",
    "rosario": "ROS",
    "puerto iguazu": "IGR",
    "iguazu falls argentina": "IGR",
    "mar del plata": "MDQ",

    # Chile 智利
    "santiago": "SCL",
    "santiago de chile": "SCL",
    "valparaiso": "SCL",
    "punta arenas": "PUQ",
    "puerto natales": "PNT",
    "calama": "CJC",
    "san pedro de atacama": "CJC",
    "atacama desert": "CJC",
    "easter island": "IPC",
    "rapa nui": "IPC",
    "puerto montt": "PMC",
    "antofagasta": "ANF",
    "concepcion": "CCP",

    # Peru 秘鲁
    "lima": "LIM",
    "cusco": "CUZ",
    "cuzco": "CUZ",
    "machu picchu": "CUZ",
    "arequipa": "AQP",
    "iquitos": "IQT",
    "puno": "JUL",
    "juliaca": "JUL",
    "trujillo": "TRU",
    "puerto maldonado": "PEM",

    # Colombia 哥伦比亚
    "bogota": "BOG",
    "bogotá": "BOG",
    "medellin": "MDE",
    "medellín": "MDE",
    "cartagena": "CTG",
    "cali": "CLO",
    "barranquilla": "BAQ",
    "santa marta": "SMR",
    "san andres": "ADZ",
    "pereira": "PEI",
    "bucaramanga": "BGA",

    # Ecuador 厄瓜多尔
    "quito": "UIO",
    "guayaquil": "GYE",
    "cuenca": "CUE",
    "galapagos": "GPS",
    "galapagos islands": "GPS",
    "baltra": "GPS",
    "san cristobal": "SCY",
    "manta": "MEC",

    # Bolivia 玻利维亚
    "la paz": "LPB",
    "santa cruz bolivia": "VVI",
    "sucre": "SRE",
    "cochabamba": "CBB",
    "uyuni": "UYU",
    "salar de uyuni": "UYU",

    # Uruguay 乌拉圭
    "montevideo": "MVD",
    "punta del este": "PDP",
    "colonia del sacramento": "MVD",

    # Paraguay 巴拉圭
    "asuncion": "ASU",
    "asunción": "ASU",
    "ciudad del este": "AGT",

    # Venezuela 委内瑞拉
    "caracas": "CCS",
    "maracaibo": "MAR",
    "valencia venezuela": "VLN",
    "margarita island": "PMV",
    "porlamar": "PMV",

    # ==========================================
    # Africa 非洲
    # ==========================================

    # South Africa 南非
    "johannesburg": "JNB",
    "cape town": "CPT",
    "durban": "DUR",
    "pretoria": "JNB",
    "port elizabeth": "PLZ",
    "gqeberha": "PLZ",
    "bloemfontein": "BFN",
    "george": "GRJ",
    "east london": "ELS",
    "nelspruit": "MQP",
    "mbombela": "MQP",
    "kruger national park": "MQP",
    "skukuza": "SZK",

    # Egypt 埃及
    "cairo": "CAI",
    "alexandria egypt": "HBE",
    "luxor": "LXR",
    "aswan": "ASW",
    "hurghada": "HRG",
    "sharm el sheikh": "SSH",
    "sharm el-sheikh": "SSH",
    "marsa alam": "RMF",
    "giza": "CAI",
    "abu simbel": "ABS",

    # Morocco 摩洛哥
    "casablanca": "CMN",
    "marrakech": "RAK",
    "marrakesh": "RAK",
    "rabat": "RBA",
    "fes": "FEZ",
    "fez": "FEZ",
    "tangier": "TNG",
    "agadir": "AGA",
    "essaouira": "ESU",
    "ouarzazate": "OZZ",
    "chefchaouen": "TNG",

    # Kenya 肯尼亚
    "nairobi": "NBO",
    "mombasa": "MBA",
    "malindi": "MYD",
    "kisumu": "KIS",
    "diani beach": "UKA",
    "masai mara": "OLX",
    "maasai mara": "OLX",

    # Tanzania 坦桑尼亚
    "dar es salaam": "DAR",
    "zanzibar": "ZNZ",
    "arusha": "JRO",
    "kilimanjaro": "JRO",
    "moshi": "JRO",
    "dodoma": "DOD",
    "mwanza": "MWZ",
    "serengeti": "SEU",

    # Tunisia 突尼斯
    "tunis": "TUN",
    "djerba": "DJE",
    "monastir": "MIR",
    "hammamet": "NBE",
    "sousse": "MIR",
    "tozeur": "TOE",

    # Ethiopia 埃塞俄比亚
    "addis ababa": "ADD",
    "dire dawa": "DIR",
    "bahir dar": "BJR",
    "gondar": "GDQ",
    "lalibela": "LLI",
    "mekelle": "MQX",

    # Uganda 乌干达
    "kampala": "EBB",
    "entebbe": "EBB",
    "jinja": "EBB",

    # Madagascar 马达加斯加
    "antananarivo": "TNR",
    "nosy be": "NOS",
    "toamasina": "TMM",
    "morondava": "MOQ",
    "mahajanga": "MJN",
    "toliara": "TLE",

    # Mauritius 毛里求斯
    "mauritius": "MRU",
    "port louis": "MRU",
    "grand baie": "MRU",
    "rodrigues": "RRG",

    # Seychelles 塞舌尔
    "seychelles": "SEZ",
    "victoria seychelles": "SEZ",
    "mahe": "SEZ",
    "mahé": "SEZ",
    "praslin": "PRI",
    "la digue": "PRI",

    # Nigeria 尼日利亚
    "lagos": "LOS",
    "abuja": "ABV",
    "kano": "KAN",
    "port harcourt": "PHC",
    "enugu": "ENU",
    "benin city": "BNI",

    # Ghana 加纳
    "accra": "ACC",
    "kumasi": "KMS",
    "tamale": "TML",
    "takoradi": "TKD",
}
