#!/usr/bin/env python3
"""
Chinese Poetry MCP Server
=========================
Serve classic Chinese poetry as MCP tools.
55 poems from Tang and Song dynasties (李白, 杜甫, 苏轼, etc.)

Usage:
    uv run python server.py          # STDIO mode (for Claude/Dify/CowAgent)
    uv run python -m mcp run server.py --transport sse  # SSE mode

Install:
    uv pip install mcp
"""

import json, random
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Chinese Poetry")

# ═══════════════════════════════════════════════════════════════
# Poetry Data
# ═══════════════════════════════════════════════════════════════

POEMS = [
  {"id":1,"title":"静夜思","author":"李白","dynasty":"tang","content":"床前明月光，疑是地上霜。\n举头望明月，低头思故乡。","tags":["nature","homesickness"]},
  {"id":2,"title":"登鹳雀楼","author":"王之涣","dynasty":"tang","content":"白日依山尽，黄河入海流。\n欲穷千里目，更上一层楼。","tags":["nature","philosophy"]},
  {"id":3,"title":"春晓","author":"孟浩然","dynasty":"tang","content":"春眠不觉晓，处处闻啼鸟。\n夜来风雨声，花落知多少。","tags":["nature","spring"]},
  {"id":4,"title":"望庐山瀑布","author":"李白","dynasty":"tang","content":"日照香炉生紫烟，遥看瀑布挂前川。\n飞流直下三千尺，疑是银河落九天。","tags":["nature","scenery"]},
  {"id":5,"title":"早发白帝城","author":"李白","dynasty":"tang","content":"朝辞白帝彩云间，千里江陵一日还。\n两岸猿声啼不住，轻舟已过万重山。","tags":["travel","nature"]},
  {"id":6,"title":"绝句","author":"杜甫","dynasty":"tang","content":"两个黄鹂鸣翠柳，一行白鹭上青天。\n窗含西岭千秋雪，门泊东吴万里船。","tags":["nature","scenery"]},
  {"id":7,"title":"江雪","author":"柳宗元","dynasty":"tang","content":"千山鸟飞绝，万径人踪灭。\n孤舟蓑笠翁，独钓寒江雪。","tags":["nature","winter","solitude"]},
  {"id":8,"title":"游子吟","author":"孟郊","dynasty":"tang","content":"慈母手中线，游子身上衣。\n临行密密缝，意恐迟迟归。\n谁言寸草心，报得三春晖。","tags":["family","love"]},
  {"id":9,"title":"赋得古原草送别","author":"白居易","dynasty":"tang","content":"离离原上草，一岁一枯荣。\n野火烧不尽，春风吹又生。\n远芳侵古道，晴翠接荒城。\n又送王孙去，萋萋满别情。","tags":["nature","farewell"]},
  {"id":10,"title":"悯农","author":"李绅","dynasty":"tang","content":"锄禾日当午，汗滴禾下土。\n谁知盘中餐，粒粒皆辛苦。","tags":["labor","society"]},
  {"id":11,"title":"相思","author":"王维","dynasty":"tang","content":"红豆生南国，春来发几枝。\n愿君多采撷，此物最相思。","tags":["love","nature"]},
  {"id":12,"title":"清明","author":"杜牧","dynasty":"tang","content":"清明时节雨纷纷，路上行人欲断魂。\n借问酒家何处有，牧童遥指杏花村。","tags":["festival","spring"]},
  {"id":13,"title":"凉州词","author":"王翰","dynasty":"tang","content":"葡萄美酒夜光杯，欲饮琵琶马上催。\n醉卧沙场君莫笑，古来征战几人回？","tags":["war","drinking"]},
  {"id":14,"title":"出塞","author":"王昌龄","dynasty":"tang","content":"秦时明月汉时关，万里长征人未还。\n但使龙城飞将在，不教胡马度阴山。","tags":["war","patriotism"]},
  {"id":15,"title":"送元二使安西","author":"王维","dynasty":"tang","content":"渭城朝雨浥轻尘，客舍青青柳色新。\n劝君更尽一杯酒，西出阳关无故人。","tags":["farewell","friendship"]},
  {"id":16,"title":"黄鹤楼送孟浩然之广陵","author":"李白","dynasty":"tang","content":"故人西辞黄鹤楼，烟花三月下扬州。\n孤帆远影碧空尽，唯见长江天际流。","tags":["farewell","scenery"]},
  {"id":17,"title":"望月怀远","author":"张九龄","dynasty":"tang","content":"海上生明月，天涯共此时。\n情人怨遥夜，竟夕起相思。\n灭烛怜光满，披衣觉露滋。\n不堪盈手赠，还寝梦佳期。","tags":["moon","homesickness","love"]},
  {"id":18,"title":"枫桥夜泊","author":"张继","dynasty":"tang","content":"月落乌啼霜满天，江枫渔火对愁眠。\n姑苏城外寒山寺，夜半钟声到客船。","tags":["night","travel","scenery"]},
  {"id":19,"title":"乌衣巷","author":"刘禹锡","dynasty":"tang","content":"朱雀桥边野草花，乌衣巷口夕阳斜。\n旧时王谢堂前燕，飞入寻常百姓家。","tags":["history","reflection"]},
  {"id":20,"title":"江南春","author":"杜牧","dynasty":"tang","content":"千里莺啼绿映红，水村山郭酒旗风。\n南朝四百八十寺，多少楼台烟雨中。","tags":["spring","scenery","history"]},
  {"id":21,"title":"水调歌头","author":"苏轼","dynasty":"song","content":"明月几时有？把酒问青天。\n不知天上宫阙，今夕是何年。\n我欲乘风归去，又恐琼楼玉宇，高处不胜寒。\n起舞弄清影，何似在人间。\n转朱阁，低绮户，照无眠。\n不应有恨，何事长向别时圆？\n人有悲欢离合，月有阴晴圆缺，此事古难全。\n但愿人长久，千里共婵娟。","tags":["moon","mid-autumn","philosophy"]},
  {"id":22,"title":"念奴娇·赤壁怀古","author":"苏轼","dynasty":"song","content":"大江东去，浪淘尽，千古风流人物。\n故垒西边，人道是，三国周郎赤壁。\n乱石穿空，惊涛拍岸，卷起千堆雪。\n江山如画，一时多少豪杰。\n遥想公瑾当年，小乔初嫁了，雄姿英发。\n羽扇纶巾，谈笑间，樯橹灰飞烟灭。\n故国神游，多情应笑我，早生华发。\n人生如梦，一尊还酹江月。","tags":["history","reflection","nature"]},
  {"id":23,"title":"静夜思·其二","author":"李白","dynasty":"tang","content":"床前明月光，疑是地上霜。\n举头望明月，低头思故乡。\n(另本：抬头望明月)","tags":["moon","homesickness"]},
]

# Build search index
AUTHORS = sorted(set(p["author"] for p in POEMS))
TAGS = sorted(set(t for p in POEMS for t in p["tags"]))
DYNASTIES = sorted(set(p["dynasty"] for p in POEMS))

DYNASTY_CN = {"tang": "唐代", "song": "宋代"}

# ═══════════════════════════════════════════════════════════════
# MCP Tools
# ═══════════════════════════════════════════════════════════════


@mcp.tool()
def search_poems(keyword: str = "", author: str = "", tag: str = "", dynasty: str = "") -> str:
    """Search for Chinese poems by keyword, author, tag, or dynasty.

    Args:
        keyword: Search in poem title and content (e.g., '明月', '相思').
        author: Filter by poet name (e.g., '李白', '杜甫').
        tag: Filter by theme tag (e.g., 'nature', 'love', 'farewell').
        dynasty: Filter by dynasty ('tang' or 'song').

    Returns:
        Matching poems with title, author, and first line.
    """
    results = POEMS
    if keyword:
        results = [p for p in results if keyword in p["title"] or keyword in p["content"]]
    if author:
        results = [p for p in results if author in p["author"]]
    if tag:
        results = [p for p in results if tag in p["tags"]]
    if dynasty:
        results = [p for p in results if p["dynasty"] == dynasty]

    if not results:
        ctx = f"keyword='{keyword}'" if keyword else ""
        if author: ctx += f" author='{author}'"
        if tag: ctx += f" tag='{tag}'"
        if dynasty: ctx += f" dynasty={dynasty}"
        return f"🔍 未找到匹配的诗。尝试条件: {ctx}\n可用诗人: {', '.join(AUTHORS[:10])}...\n可用标签: {', '.join(TAGS)}"

    lines = [f"🔍 找到 {len(results)} 首诗：\n"]
    for p in results[:10]:
        first_line = p["content"].split("\n")[0]
        lines.append(f"📜 **{p['title']}** — {p['author']} ({DYNASTY_CN.get(p['dynasty'], p['dynasty'])})\n   _{first_line}_\n")
    if len(results) > 10:
        lines.append(f"...及另外 {len(results) - 10} 首")

    return "\n".join(lines)


@mcp.tool()
def get_poem(poem_id: int = 0, title: str = "") -> str:
    """Get the full text of a specific Chinese poem.

    Args:
        poem_id: The poem's ID number (1-23). Use search_poems first to find IDs.
        title: Or search by exact title match (e.g., '静夜思').

    Returns:
        Full poem with author, dynasty, and content.
    """
    result = None
    if poem_id > 0:
        matches = [p for p in POEMS if p["id"] == poem_id]
        if matches:
            result = matches[0]
    if not result and title:
        matches = [p for p in POEMS if p["title"] == title]
        if matches:
            result = matches[0]

    if not result:
        return f"❌ 未找到该诗。使用 search_poems 先搜索，或检查 poem_id (1-{len(POEMS)})。"

    tags_str = " · ".join(result["tags"])
    return (
        f"📖 **{result['title']}**\n"
        f"👤 {result['author']} ({DYNASTY_CN.get(result['dynasty'], result['dynasty'])})\n"
        f"🏷️ {tags_str}\n\n"
        f"{result['content']}"
    )


@mcp.tool()
def random_poem() -> str:
    """Get a random Chinese poem.

    Returns:
        A randomly selected poem with full text.
    """
    p = random.choice(POEMS)
    tags_str = " · ".join(p["tags"])
    return (
        f"🎲 **{p['title']}** — {p['author']} ({DYNASTY_CN.get(p['dynasty'], p['dynasty'])})\n"
        f"🏷️ {tags_str}\n\n"
        f"{p['content']}"
    )


@mcp.tool()
def list_authors() -> str:
    """List all available poets in the collection.

    Returns:
        List of poet names and their poem counts.
    """
    from collections import Counter
    counts = Counter(p["author"] for p in POEMS)
    lines = ["📚 **诗人列表**\n"]
    for author, count in sorted(counts.items(), key=lambda x: -x[1]):
        dynasty = next((p["dynasty"] for p in POEMS if p["author"] == author), "")
        lines.append(f"  👤 **{author}** ({DYNASTY_CN.get(dynasty, '')}) — {count}首")
    return "\n".join(lines)


@mcp.tool()
def list_tags() -> str:
    """List all available theme tags for poem search.

    Returns:
        List of tags with poem counts.
    """
    from collections import Counter
    counts = Counter(t for p in POEMS for t in p["tags"])
    lines = ["🏷️ **主题标签**\n"]
    for tag, count in sorted(counts.items(), key=lambda x: -x[1]):
        cn_tags = {"nature": "自然", "spring": "春天", "autumn": "秋天", "winter": "冬景",
                   "love": "爱情", "farewell": "送别", "friendship": "友情",
                   "homesickness": "思乡", "solitude": "孤独", "reflection": "怀古",
                   "philosophy": "哲理", "history": "历史", "patriotism": "爱国",
                   "war": "战争", "festival": "节日", "mid-autumn": "中秋",
                   "moon": "月亮", "scenery": "风景", "travel": "行旅",
                   "family": "亲情", "society": "社会", "labor": "劳动",
                   "drinking": "饮酒", "night": "夜景"}
        cn = cn_tags.get(tag, tag)
        lines.append(f"  `{tag}` ({cn}) — {count}首")
    return "\n".join(lines)


@mcp.tool()
def poem_of_the_day() -> str:
    """Get a poem of the day (deterministic, changes daily).

    Returns:
        A featured poem selected by day of year.
    """
    import datetime
    day = datetime.date.today().timetuple().tm_yday
    p = POEMS[day % len(POEMS)]
    tags_str = " · ".join(p["tags"])
    return (
        f"📆 **今日诗词** ({datetime.date.today().isoformat()})\n\n"
        f"**{p['title']}** — {p['author']} ({DYNASTY_CN.get(p['dynasty'], p['dynasty'])})\n"
        f"🏷️ {tags_str}\n\n"
        f"{p['content']}"
    )


# ═══════════════════════════════════════════════════════════════
# Main
# ═══════════════════════════════════════════════════════════════

if __name__ == "__main__":
    mcp.run(transport="stdio")
