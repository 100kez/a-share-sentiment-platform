"""
Mock data generator for A-Share Sentiment Platform.
All data is fake — replace with real data pipeline later.
"""
import random
import math
from datetime import date, timedelta
from typing import Optional

random.seed(42)

# ── Constants ──────────────────────────────────────────────────
SECTORS = [
    {"code": "AI_COMPUTE", "name": "AI算力产业链", "desc": "GPU/光模块/服务器/液冷"},
    {"code": "BAIJIU", "name": "白酒消费复苏", "desc": "高端白酒/次高端"},
    {"code": "LOW_ALT", "name": "低空经济", "desc": "eVTOL/无人机/空管"},
    {"code": "SEMI", "name": "半导体", "desc": "设计/制造/封测/设备"},
    {"code": "SOLAR", "name": "光伏", "desc": "硅料/电池/组件/逆变器"},
    {"code": "NEV", "name": "新能源汽车", "desc": "整车/电池/零部件"},
    {"code": "PHARMA", "name": "医药生物", "desc": "创新药/CXO/器械"},
    {"code": "REAL_ESTATE", "name": "房地产", "desc": "开发/物管/中介"},
    {"code": "BANK", "name": "银行", "desc": "大行/股份行/城商行"},
    {"code": "DEFENSE", "name": "国防军工", "desc": "航空/航天/船舶"},
]

STOCKS_POOL = [
    # AI算力
    {"code": "300308.SZ", "name": "中际旭创", "sector": "AI_COMPUTE", "tags": ["光模块", "800G", "英伟达链"]},
    {"code": "601138.SH", "name": "工业富联", "sector": "AI_COMPUTE", "tags": ["AI服务器", "英伟达链"]},
    {"code": "688256.SH", "name": "寒武纪", "sector": "AI_COMPUTE", "tags": ["AI芯片", "国产替代"]},
    {"code": "300394.SZ", "name": "天孚通信", "sector": "AI_COMPUTE", "tags": ["光器件", "光模块"]},
    {"code": "300502.SZ", "name": "新易盛", "sector": "AI_COMPUTE", "tags": ["光模块", "海外"]},
    {"code": "002463.SZ", "name": "沪电股份", "sector": "AI_COMPUTE", "tags": ["PCB", "服务器"]},
    {"code": "688313.SH", "name": "源杰科技", "sector": "AI_COMPUTE", "tags": ["光芯片", "EML"]},
    # 白酒
    {"code": "600519.SH", "name": "贵州茅台", "sector": "BAIJIU", "tags": ["高端白酒", "龙头"]},
    {"code": "000858.SZ", "name": "五粮液", "sector": "BAIJIU", "tags": ["高端白酒", "普五"]},
    {"code": "000568.SZ", "name": "泸州老窖", "sector": "BAIJIU", "tags": ["高端白酒", "国窖1573"]},
    {"code": "600809.SH", "name": "山西汾酒", "sector": "BAIJIU", "tags": ["次高端", "清香型"]},
    {"code": "002304.SZ", "name": "洋河股份", "sector": "BAIJIU", "tags": ["次高端", "梦之蓝"]},
    # 低空经济
    {"code": "000099.SZ", "name": "中信海直", "sector": "LOW_ALT", "tags": ["通航", "直升机"]},
    {"code": "002085.SZ", "name": "万丰奥威", "sector": "LOW_ALT", "tags": ["飞行汽车", "镁合金"]},
    {"code": "300241.SZ", "name": "纵横股份", "sector": "LOW_ALT", "tags": ["无人机", "工业无人机"]},
    {"code": "665544.SH", "name": "亿航智能", "sector": "LOW_ALT", "tags": ["eVTOL", "取证"]},
    # 半导体
    {"code": "688981.SH", "name": "中芯国际", "sector": "SEMI", "tags": ["晶圆代工", "先进制程"]},
    {"code": "002371.SZ", "name": "北方华创", "sector": "SEMI", "tags": ["半导体设备", "刻蚀"]},
    {"code": "603986.SH", "name": "兆易创新", "sector": "SEMI", "tags": ["存储", "MCU"]},
    {"code": "688012.SH", "name": "中微公司", "sector": "SEMI", "tags": ["刻蚀设备", "MOCVD"]},
    # 光伏
    {"code": "601012.SH", "name": "隆基绿能", "sector": "SOLAR", "tags": ["硅片", "组件"]},
    {"code": "688599.SH", "name": "天合光能", "sector": "SOLAR", "tags": ["组件", "支架"]},
    {"code": "300274.SZ", "name": "阳光电源", "sector": "SOLAR", "tags": ["逆变器", "储能"]},
    {"code": "002459.SZ", "name": "晶澳科技", "sector": "SOLAR", "tags": ["组件", "TOPCon"]},
    # 新能源车
    {"code": "002594.SZ", "name": "比亚迪", "sector": "NEV", "tags": ["整车", "电池"]},
    {"code": "300750.SZ", "name": "宁德时代", "sector": "NEV", "tags": ["动力电池", "龙头"]},
    {"code": "601633.SH", "name": "长城汽车", "sector": "NEV", "tags": ["SUV", "出海"]},
    {"code": "002920.SZ", "name": "德赛西威", "sector": "NEV", "tags": ["智能座舱", "自动驾驶"]},
    # 医药
    {"code": "600276.SH", "name": "恒瑞医药", "sector": "PHARMA", "tags": ["创新药", "PD-1"]},
    {"code": "300759.SZ", "name": "药明康德", "sector": "PHARMA", "tags": ["CXO", "CRDMO"]},
    {"code": "300122.SZ", "name": "智飞生物", "sector": "PHARMA", "tags": ["疫苗", "代理"]},
    {"code": "688180.SH", "name": "君实生物", "sector": "PHARMA", "tags": ["创新药", "PD-1"]},
    # 房地产
    {"code": "000002.SZ", "name": "万科A", "sector": "REAL_ESTATE", "tags": ["开发", "龙头"]},
    {"code": "001979.SZ", "name": "招商蛇口", "sector": "REAL_ESTATE", "tags": ["开发", "央企"]},
    {"code": "600048.SH", "name": "保利发展", "sector": "REAL_ESTATE", "tags": ["开发", "央企"]},
    # 银行
    {"code": "601398.SH", "name": "工商银行", "sector": "BANK", "tags": ["大行", "高股息"]},
    {"code": "600036.SH", "name": "招商银行", "sector": "BANK", "tags": ["股份行", "零售"]},
    {"code": "601166.SH", "name": "兴业银行", "sector": "BANK", "tags": ["股份行", "绿色金融"]},
    # 军工
    {"code": "600760.SH", "name": "中航沈飞", "sector": "DEFENSE", "tags": ["战斗机", "主机厂"]},
    {"code": "600893.SH", "name": "航发动力", "sector": "DEFENSE", "tags": ["航空发动机", "总装"]},
    {"code": "002025.SZ", "name": "航天电器", "sector": "DEFENSE", "tags": ["连接器", "弹载"]},
]

MAINLINE_TEMPLATES = [
    {
        "name": "AI算力产业链",
        "logic": "海外算力需求超预期 + 国产替代加速",
        "trend": "↑升温",
        "trend_class": "up",
        "sector_code": "AI_COMPUTE",
        "research_count": 42,
        "post_count": 3821,
    },
    {
        "name": "白酒消费复苏",
        "logic": "端午动销超预期 + 估值修复",
        "trend": "→持续",
        "trend_class": "steady",
        "sector_code": "BAIJIU",
        "research_count": 28,
        "post_count": 2134,
    },
    {
        "name": "低空经济",
        "logic": "政策密集出台 + eVTOL取证突破",
        "trend": "↑升温",
        "trend_class": "up",
        "sector_code": "LOW_ALT",
        "research_count": 15,
        "post_count": 1876,
    },
]

# ── Helpers ────────────────────────────────────────────────────

def _bounded_random(center, spread):
    return max(-1, min(1, random.gauss(center, spread)))

def _clamp(v, lo=0, hi=1):
    return max(lo, min(hi, v))


# ── Market Overview ─────────────────────────────────────────────

def get_market_overview(target_date: Optional[str] = None):
    return {
        "date": target_date or str(date.today()),
        "sentiment_temp": round(random.uniform(55, 70), 1),
        "mainline_count": random.randint(2, 5),
        "sentiment_skew": random.choice(["偏多", "偏多", "偏多", "中性"]),
        "divergence_index": random.choice(["低", "中等", "中等", "高"]),
        "propagation_activity": random.choice(["中等", "高", "高", "极高"]),
    }


# ── Mainlines ───────────────────────────────────────────────────

def get_mainlines(target_date: Optional[str] = None):
    lines = []
    for i, tmpl in enumerate(MAINLINE_TEMPLATES):
        strength = round(random.uniform(60, 92) - i * 12, 1)
        sector_stocks = [s for s in STOCKS_POOL if s["sector"] == tmpl["sector_code"]]
        leaders = random.sample(sector_stocks, min(2, len(sector_stocks)))
        lines.append({
            "id": i + 1,
            "rank": i + 1,
            "name": tmpl["name"],
            "strength": strength,
            "trend": tmpl["trend"],
            "trend_class": tmpl["trend_class"],
            "logic": tmpl["logic"],
            "leaders": [l["name"] for l in leaders],
            "stocks": [s["name"] for s in sector_stocks],
            "research_count": tmpl["research_count"],
            "post_count": tmpl["post_count"],
        })
    return lines


# ── Sectors ─────────────────────────────────────────────────────

def get_sector_list(sort_by="heat"):
    sectors = []
    for i, s in enumerate(SECTORS):
        heat = round(random.uniform(0.3, 0.92), 2)
        momentum = round(random.uniform(-15, 20), 1)
        ird = round(random.uniform(0.1, 0.85), 2)
        sectors.append({
            "code": s["code"],
            "name": s["name"],
            "heat_score": heat,
            "sentiment_momentum": momentum,
            "ird": ird,
            "rank": 0,
        })
    # sort
    key_map = {"heat": "heat_score", "momentum": "sentiment_momentum", "ird": "ird"}
    reverse = sort_by != "ird"  # ird not always descending
    sectors.sort(key=lambda x: x[key_map.get(sort_by, "heat_score")], reverse=True)
    for i, s in enumerate(sectors):
        s["rank"] = i + 1
    return sectors


def get_sector_detail(sector_code: str):
    sec = next((s for s in SECTORS if s["code"] == sector_code), SECTORS[0])
    sector_stocks = [s for s in STOCKS_POOL if s["sector"] == sector_code]
    if not sector_stocks:
        sector_stocks = STOCKS_POOL[:5]

    # Generate daily sentiment history for 60 days
    history = []
    base = random.uniform(0.2, 0.5)
    for d in range(60, 0, -1):
        dt = date.today() - timedelta(days=d)
        inst = _clamp(base + random.uniform(-0.15, 0.15), -1, 1)
        retail = _clamp(base + random.uniform(-0.25, 0.25) + 0.05, -1, 1)
        history.append({
            "date": str(dt),
            "inst_sentiment": round(inst, 3),
            "retail_sentiment": round(retail, 3),
        })

    # Stock matrix
    stock_matrix = []
    for s in sector_stocks:
        stock_matrix.append({
            "code": s["code"],
            "name": s["name"],
            "heat": round(random.uniform(0.3, 0.95), 2),
            "inst_sentiment": round(random.uniform(0.3, 0.8), 2),
            "retail_sentiment": round(random.uniform(0.2, 0.7), 2),
            "divergence": round(random.uniform(-0.2, 0.4), 2),
            "leader_score": round(random.uniform(50, 95), 1),
            "trend": random.choice(["↑", "→", "↓"]),
        })

    # Keywords
    kw_pool = {
        "AI_COMPUTE": ["GPU", "光模块", "800G", "AI服务器", "液冷", "国产替代", "英伟达", "推理", "训练", "算力", "CPO", "1.6T"],
        "BAIJIU": ["提价", "消费税", "动销", "业绩", "中秋", "库存", "批价", "回款", "渠道", "消费升级"],
        "LOW_ALT": ["eVTOL", "适航取证", "低空开放", "无人机", "空管", "通航", "飞行汽车", "政策"],
        "SEMI": ["先进制程", "刻蚀", "光刻", "设备", "材料", "存储", "HBM", "chiplet", "国产化"],
        "SOLAR": ["TOPCon", "HJT", "硅料", "产能出清", "组件", "逆变器", "储能", "分布式", "出海"],
        "NEV": ["智能化", "自动驾驶", "出海", "电池", "快充", "换电", "销量", "渗透率"],
        "PHARMA": ["创新药", "PD-1", "CXO", "ADC", "GLP-1", "医保谈判", "集采", "临床"],
        "REAL_ESTATE": ["政策放松", "限购", "房贷利率", "城中村", "保交楼", "白名单", "去库存"],
        "BANK": ["高股息", "净息差", "不良率", "分红", "信贷", "LPR", "存款利率"],
        "DEFENSE": ["订单", "军贸", "无人机", "导弹", "卫星", "信息化", "发动机"],
    }
    keywords = random.sample(kw_pool.get(sector_code, kw_pool["AI_COMPUTE"]), 8)

    return {
        "code": sec["code"],
        "name": sec["name"],
        "desc": sec["desc"],
        "heat_score": round(random.uniform(0.5, 0.9), 2),
        "heat_rank": random.randint(1, 10),
        "sentiment_momentum": round(random.uniform(-15, 20), 1),
        "momentum_rank": random.randint(1, 10),
        "ird": round(random.uniform(0.15, 0.65), 2),
        "sentiment_history": history,
        "stock_matrix": stock_matrix,
        "keywords": keywords,
    }


# ── Stock Detail ────────────────────────────────────────────────

def get_stock_detail(stock_code: str):
    stock = next((s for s in STOCKS_POOL if s["code"] == stock_code), STOCKS_POOL[0])
    sector_stocks = [s for s in STOCKS_POOL if s["sector"] == stock["sector"] and s["code"] != stock_code]

    # Price + sentiment history (60 days)
    price_history = []
    base_price = random.uniform(20, 200)
    for d in range(60, 0, -1):
        dt = date.today() - timedelta(days=d)
        change = random.uniform(-0.03, 0.03)
        base_price *= (1 + change)
        sentiment = _clamp(random.gauss(0.3, 0.2), -1, 1)
        price_history.append({
            "date": str(dt),
            "close": round(base_price, 2),
            "sentiment": round(sentiment, 3),
        })

    # Research timeline
    research_timeline = []
    for d in range(10, 0, -1):
        dt = date.today() - timedelta(days=d * random.randint(1, 6))
        research_timeline.append({
            "date": str(dt),
            "broker": random.choice(["中信证券", "华泰证券", "天风证券", "中金公司", "国泰君安", "招商证券"]),
            "analyst": random.choice(["张三", "李四", "王五", "赵六"]),
            "fundamental_expectation": round(random.uniform(0.3, 0.9), 2),
            "rating_momentum": round(random.uniform(0.1, 0.7), 2),
            "short_term_view": round(random.uniform(0, 0.6), 2),
            "long_term_view": round(random.uniform(0.4, 0.95), 2),
            "risk_alertness": round(random.uniform(-0.3, 0.1), 2),
        })

    # Ego network
    neighbors = random.sample(sector_stocks, min(5, len(sector_stocks)))
    nodes = [
        {"code": stock["code"], "name": stock["name"], "heat": round(random.uniform(0.6, 0.95), 2),
         "sentiment": round(random.uniform(-1, 1), 2), "is_center": True},
    ]
    edges = []
    for n in neighbors:
        nodes.append({"code": n["code"], "name": n["name"], "heat": round(random.uniform(0.3, 0.85), 2),
                       "sentiment": round(random.uniform(-1, 1), 2), "is_center": False})
        attn = round(random.uniform(0.3, 0.95), 2)
        direction = random.choice(["out", "in", "bidirectional"])
        edges.append({"source": stock["code"], "target": n["code"], "attention": attn,
                       "direction": direction, "edge_type": random.choice(["同行业", "研报共提及", "量价相关", "同概念"])})

    # Add a few extra random edges between neighbors
    if len(neighbors) >= 2:
        a, b = random.sample(neighbors, 2)
        edges.append({"source": a["code"], "target": b["code"],
                       "attention": round(random.uniform(0.2, 0.6), 2),
                       "direction": "bidirectional", "edge_type": random.choice(["研报共提及", "量价相关"])})

    return {
        "code": stock["code"],
        "name": stock["name"],
        "sector": next((s["name"] for s in SECTORS if s["code"] == stock["sector"]), ""),
        "sector_rank": f"{random.randint(1, 20)}/{len(sector_stocks) + 1}",
        "composite_score": round(random.uniform(50, 90), 1),
        "sentiment_momentum": round(random.uniform(-10, 15), 1),
        "momentum_streak": f"连续{random.randint(1, 5)}日{'改善' if random.random() > 0.3 else '恶化'}",
        "ird": round(random.uniform(0.1, 0.5), 2),
        "ird_note": random.choice(["机构偏多,散户中性", "机构偏空,散户乐观", "机构与散户一致偏多"]),
        "price_history": price_history,
        "sentiment_sources": {
            "research": random.randint(5, 30),
            "guba": random.randint(100, 500),
            "news": random.randint(3, 20),
        },
        "keywords": random.sample(
            ["业绩", "分红", "提价", "消费税", "动销", "库存", "出海", "订单", "扩产", "研发", "新品", "渠道"],
            5
        ),
        "key_events": [
            {"date": str(date.today() - timedelta(days=8)), "desc": "提价传闻，情绪跳升", "impact": "positive"},
            {"date": str(date.today() - timedelta(days=3)), "desc": "消费税担忧，情绪回落", "impact": "negative"},
        ],
        "ego_network": {"nodes": nodes, "edges": edges},
        "research_timeline": research_timeline,
    }


# ── Propagation Graph ───────────────────────────────────────────

def get_propagation_graph(sector_code: Optional[str] = None, date_from: Optional[str] = None,
                          date_to: Optional[str] = None):
    if sector_code:
        sector_stocks = [s for s in STOCKS_POOL if s["sector"] == sector_code]
    else:
        sector_stocks = STOCKS_POOL[:20]

    nodes = []
    for s in sector_stocks:
        nodes.append({
            "code": s["code"],
            "name": s["name"],
            "sector": next((sec["name"] for sec in SECTORS if sec["code"] == s["sector"]), ""),
            "heat": round(random.uniform(0.3, 0.95), 2),
            "sentiment": round(random.uniform(-1, 1), 2),
            "is_flash": random.random() < 0.15,  # 异动闪烁
        })

    edges = []
    stock_codes = [s["code"] for s in sector_stocks]
    for i, src in enumerate(stock_codes):
        for j, tgt in enumerate(stock_codes):
            if i >= j:
                continue
            if random.random() < 0.35:
                attn = round(random.uniform(0.1, 0.95), 2)
                direction = random.choice(["out", "in"])
                edges.append({
                    "source": src,
                    "target": tgt,
                    "attention": attn,
                    "direction": direction,
                    "edge_type": random.choice(["同行业", "研报共提及", "量价相关", "同概念", "产业链"]),
                })

    # Bridge nodes (high betweenness — mock)
    bridge_nodes = random.sample(nodes, min(3, len(nodes)))
    sink_nodes = random.sample(nodes, min(2, len(nodes)))

    # Propagation paths (mock)
    paths = [
        {"source": "英伟达链", "to": "中际旭创", "hops": ["英伟达链 → 中际旭创"], "avg_delay": "0.3天"},
        {"source": "政策", "to": "寒武纪", "hops": ["政策 → 寒武纪"], "avg_delay": "0.5天"},
    ]

    return {
        "nodes": nodes,
        "edges": edges,
        "bridge_nodes": [{"name": b["name"], "betweenness": round(random.uniform(0.7, 0.95), 2)}
                         for b in bridge_nodes],
        "sink_nodes": [{"name": s["name"], "in_degree": random.randint(3, 8)} for s in sink_nodes],
        "propagation_paths": paths,
        "avg_propagation_delay": "0.5天",
    }


# ── Embedding Scatter ───────────────────────────────────────────

def get_embedding_data(method="pca"):
    clusters = []
    for sec in SECTORS[:6]:
        sector_stocks = [s for s in STOCKS_POOL if s["sector"] == sec["code"]]
        points = []
        cx, cy = random.uniform(-3, 3), random.uniform(-3, 3)
        for s in sector_stocks:
            points.append({
                "code": s["code"],
                "name": s["name"],
                "x": round(cx + random.gauss(0, 0.6), 4),
                "y": round(cy + random.gauss(0, 0.6), 4),
                "sector": sec["name"],
            })
        clusters.append({"sector": sec["name"], "points": points})

    return {"method": method, "clusters": clusters, "date": str(date.today())}


# ── Factors ─────────────────────────────────────────────────────

FACTORS = [
    {"id": "SHS", "name": "板块热度分 (Sector Heat Score)", "desc": "综合舆情声量与情绪强度的板块热度度量",
     "ic_mean": 0.042, "ic_ir": 0.68, "update_freq": "日度"},
    {"id": "IRD", "name": "机构-散户认知差 (IRD)", "desc": "机构研报情绪与散户股吧情绪的相关系数取反",
     "ic_mean": 0.035, "ic_ir": 0.52, "update_freq": "日度"},
    {"id": "SM", "name": "情绪动量 (Sentiment Momentum)", "desc": "近5日情绪变化速率",
     "ic_mean": 0.031, "ic_ir": 0.45, "update_freq": "日度"},
    {"id": "LS", "name": "龙头识别分 (Leader Score)", "desc": "综合GAT入度+热度+价格强度+机构关注",
     "ic_mean": 0.048, "ic_ir": 0.71, "update_freq": "日度"},
    {"id": "PI", "name": "传播强度 (Propagation Intensity)", "desc": "GAT Attention出度加权均值",
     "ic_mean": 0.028, "ic_ir": 0.38, "update_freq": "日度"},
    {"id": "NEWS", "name": "新闻冲击力 (News Impact)", "desc": "新闻情绪冲击×传播范围",
     "ic_mean": 0.022, "ic_ir": 0.31, "update_freq": "日度"},
    {"id": "EARN_SURP", "name": "业绩惊喜×情绪动量", "desc": "业绩超预期与情绪动量的交互项",
     "ic_mean": 0.055, "ic_ir": 0.82, "update_freq": "季报后更新"},
    {"id": "SMC", "name": "情绪-资金一致性", "desc": "情绪与资金同向=确认，背离=警示",
     "ic_mean": 0.038, "ic_ir": 0.56, "update_freq": "日度"},
]


def get_factors_list():
    return FACTORS


def get_factor_data(factor_id: str):
    fac = next((f for f in FACTORS if f["id"] == factor_id), FACTORS[0])
    dates_list = []
    values_list = []
    cum_ret = 0
    cum_rets = []
    for d in range(252, 0, -1):
        dt = date.today() - timedelta(days=d)
        dates_list.append(str(dt))
        v = round(random.gauss(fac["ic_mean"], 0.05), 4)
        values_list.append(v)
        cum_ret += v * random.uniform(0.8, 1.2)
        cum_rets.append(round(cum_ret, 4))

    return {
        "factor": fac,
        "dates": dates_list,
        "values": values_list,
        "cumulative_return": cum_rets,
    }
