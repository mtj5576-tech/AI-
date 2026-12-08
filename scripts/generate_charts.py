import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch

# 配置全局样式与中文字体
plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["figure.dpi"] = 220

OUT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets")
os.makedirs(OUT_DIR, exist_ok=True)

# 统一配色方案
BG = "#F8FAFC"
CARD_BG = "#FFFFFF"
NAVY = "#0F172A"
SLATE = "#334155"
MUTED = "#64748B"
BORDER = "#CBD5E1"
GRID = "#E2E8F0"
BLUE = "#1D4ED8"
TEAL = "#0F766E"
AMBER = "#D97706"
CORAL = "#DC2626"
PURPLE = "#6D28D9"
SOFT_BLUE = "#DBEAFE"
SOFT_TEAL = "#CCFBF1"
SOFT_AMBER = "#FEF3C7"
SOFT_RED = "#FEE2E2"
SOFT_PURPLE = "#EDE9FE"


def add_header_footer(fig, title, subtitle, source_text):
    fig.patch.set_facecolor(BG)
    fig.text(0.035, 0.945, title, fontsize=17, fontweight="bold", color=NAVY, ha="left", va="top")
    fig.text(0.035, 0.902, subtitle, fontsize=10.5, color=SLATE, ha="left", va="top")
    fig.text(0.035, 0.018, source_text, fontsize=8.5, color=MUTED, ha="left", va="bottom")


# ==============================================================================
# 图 1：比特与原子的剪刀差（领袖 AGI 时间窗 vs 物理世界硬周期）
# ==============================================================================
def make_chart_1():
    fig = plt.figure(figsize=(14.5, 7.6))
    add_header_footer(
        fig,
        "图 1：比特与原子的剪刀差——前沿领袖 AGI 时间窗 vs 物理世界硬约束周期",
        "截至 2026 年 12 月：数字域能力跃升超出早年预期，但物理基建与生物时钟构成难以超频的刚性摩擦",
        "数据来源：Sam Altman (2025-2026)、Dario Amodei (2026.01)、Demis Hassabis、Ilya Sutskever (2025.11)、LBNL Queued Up 2026、IEA 及 FDA 统计"
    )

    # 左子图：四大领袖 AGI/强 AI 预测区间
    ax1 = fig.add_axes([0.115, 0.14, 0.375, 0.69])
    ax1.set_facecolor(CARD_BG)
    for spine in ["top", "right"]:
        ax1.spines[spine].set_visible(False)
    for spine in ["left", "bottom"]:
        ax1.spines[spine].set_color(BORDER)

    leaders = [
        "Sam Altman\nOpenAI",
        "Dario Amodei\nAnthropic",
        "Demis Hassabis\nDeepMind",
        "Ilya Sutskever\nSSI",
    ]
    starts = [2026.0, 2026.0, 2029.0, 2030.0]
    ends = [2027.0, 2027.5, 2031.0, 2045.0]
    colors = [BLUE, CORAL, TEAL, PURPLE]
    notes = [
        "2026 年底内部 AGI 目标\n同步承认经济采纳惯性巨大",
        "2026 至 2027 年强 AI\n押注递归科研闭环",
        "2030 年前后正负一年\n强调仍缺原创概念突破",
        "2030 至 2045 年\n从缩放时代转向研究时代",
    ]

    y_pos = np.arange(len(leaders))[::-1]
    ax1.axvline(2026.9, color=CORAL, linestyle="--", linewidth=1.3, alpha=0.75)
    ax1.text(2027.2, 3.45, "当前：2026.12", color=CORAL, fontsize=9, fontweight="bold")

    for i in range(len(leaders)):
        width = max(ends[i] - starts[i], 0.6)
        ax1.barh(y_pos[i], width, left=starts[i], height=0.46, color=colors[i], alpha=0.88, edgecolor="none")
        text_x = ends[i] + 0.55 if ends[i] < 2036 else starts[i] + 0.6
        text_color = SLATE if ends[i] < 2036 else "#FFFFFF"
        ax1.text(text_x, y_pos[i], notes[i], va="center", ha="left", fontsize=8.6, color=text_color, linespacing=1.35)

    ax1.set_yticks(y_pos)
    ax1.set_yticklabels(leaders, fontsize=9.8, color=NAVY, fontweight="bold")
    ax1.set_xlim(2025, 2047)
    ax1.set_xticks([2025, 2028, 2031, 2034, 2037, 2040, 2043, 2046])
    ax1.set_ylim(-0.6, 3.7)
    ax1.set_xlabel("公开表态指向的目标年份区间", fontsize=9.5, color=SLATE, labelpad=8)
    ax1.set_title("A. 四大前沿领袖 AGI 时间判断对照", fontsize=12, fontweight="bold", color=NAVY, loc="left", pad=10)
    ax1.xaxis.grid(True, color=GRID, linestyle="-", linewidth=0.8)
    ax1.set_axisbelow(True)

    # 右子图：数字速度 vs 物理硬周期（单位：年）
    ax2 = fig.add_axes([0.605, 0.14, 0.365, 0.69])
    ax2.set_facecolor(CARD_BG)
    for spine in ["top", "right"]:
        ax2.spines[spine].set_visible(False)
    for spine in ["left", "bottom"]:
        ax2.spines[spine].set_color(BORDER)

    items = [
        "AI 模型代际跃升",
        "AI 数据中心建设",
        "大型电力变压器交付",
        "美国电网并网等待中位数",
        "FDA I 至 III 期临床时钟",
        "大型输电与发电工程",
    ]
    mins = [0.5, 1.0, 2.0, 5.08, 6.0, 5.0]
    maxs = [1.0, 3.0, 4.0, 5.08, 7.0, 15.0]
    mids = [0.75, 2.0, 3.0, 5.08, 6.5, 10.0]
    bar_colors = [BLUE, TEAL, AMBER, CORAL, CORAL, "#991B1B"]
    labels = ["0.5 至 1 年", "1 至 3 年", "2 至 4 年", "5.1 年 / 61 个月", "6 至 7 年", "5 至 15 年"]

    y2 = np.arange(len(items))[::-1]
    for i in range(len(items)):
        # 用最大范围浅底 + 中值深条清晰呈现区间
        ax2.barh(y2[i], maxs[i], height=0.48, color=bar_colors[i], alpha=0.22)
        ax2.barh(y2[i], mids[i], height=0.48, color=bar_colors[i], alpha=0.88)
        ax2.text(maxs[i] + 0.3, y2[i], labels[i], va="center", ha="left", fontsize=9.2, color=NAVY, fontweight="bold")

    ax2.set_yticks(y2)
    ax2.set_yticklabels(items, fontsize=9.5, color=NAVY)
    ax2.set_xlim(0, 18.8)
    ax2.set_xlabel("典型交付或验证周期（年，深色为中值，浅色为上限）", fontsize=9.5, color=SLATE, labelpad=8)
    ax2.set_title("B. 数字迭代 vs 物理与监管硬约束时钟", fontsize=12, fontweight="bold", color=NAVY, loc="left", pad=10)
    ax2.xaxis.grid(True, color=GRID, linestyle="-", linewidth=0.8)
    ax2.set_axisbelow(True)

    fig.savefig(os.path.join(OUT_DIR, "01_bit_vs_atom_scissors.png"))
    plt.close(fig)


# ==============================================================================
# 图 2：2027 至 2035 年四级技术革命阶梯路线与可观测证伪指标
# ==============================================================================
def make_chart_2():
    fig = plt.figure(figsize=(15, 8.2))
    add_header_footer(
        fig,
        "图 2：2027 至 2035 年四级技术革命时间窗口与可观测证伪指标图谱",
        "未来十年不是单一奇点瞬间降临，而是沿数字自举、生物材料、能源重构、通用具身四级台阶依次兑现",
        "说明：本图为基于 2026 年底技术与物理趋势的情景推演；每阶段均设定必须满足的可公开核查里程碑，避免空泛预言"
    )

    ax = fig.add_axes([0.025, 0.08, 0.95, 0.78])
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis("off")

    stages = [
        {
            "period": "窗口一  2027 至 2028 年",
            "title": "数字域递归科研与软件自举",
            "color": BLUE,
            "soft": SOFT_BLUE,
            "mechanism": "核心机制\n长程代理接管算法实验、底层算子\n与芯片探索，突破人类工程师瓶颈",
            "kpis": [
                "1. 至少两家头部实验室确认过半\n    算法效率增益源自自主 AI 实验",
                "2. 形式化证明系统无人工草图\n    独立攻克公认前沿未解猜想",
                "3. 美国非农劳动生产率连续四季\n    稳定突破 2.5% 至 3.0% 区间",
            ],
            "bottleneck": "关键卡点：开放问题验证器缺失",
        },
        {
            "period": "窗口二  2028 至 2030 年",
            "title": "全 AI 原创新药与新材料工业化",
            "color": TEAL,
            "soft": SOFT_TEAL,
            "mechanism": "核心机制\nAI 发现的新靶点跨过三期临床，\n自动化湿实验打通吨级放大断层",
            "kpis": [
                "1. 首款全 AI 原创靶点新药跨越\n    三期临床终点获批上市",
                "2. 至少三款 AI 逆向设计新材料\n    签署百吨级以上工业采购协议",
                "3. 自主实验室闭环周期压缩 5 倍，\n    跨实验室合成复现率超 80%",
            ],
            "bottleneck": "关键卡点：生物时钟与工业中试",
        },
        {
            "period": "窗口三  2030 至 2032 年",
            "title": "表后能源破局与算力能效解耦",
            "color": AMBER,
            "soft": SOFT_AMBER,
            "mechanism": "核心机制\nSMR、地热与百小时储能表后供电，\n叠加稀疏化与专用推理芯片降耗",
            "kpis": [
                "1. 首批吉瓦级算力配套表后清洁\n    基荷电厂按期投运且未翻倍超支",
                "2. 美国并网等待中位数跌回 36 月，\n    或超 30% 新增算力用表后自供电",
                "3. 前沿推理每百万 token 单位能耗\n    较 2026 年再降两个数量级",
            ],
            "bottleneck": "关键卡点：核电审批与重型电气",
        },
        {
            "period": "窗口四  2032 至 2035 年",
            "title": "通用具身自动化与制度重塑",
            "color": PURPLE,
            "soft": SOFT_PURPLE,
            "mechanism": "核心机制\n世界模型叠加低成本灵巧硬件，\n机器人进入非标制造与线下服务",
            "kpis": [
                "1. 通用灵巧机器人单价降至 3 至\n    5 万美元，年出货破 100 万台",
                "2. 非结构化场景连续可靠性超 99%，\n    商业回本周期短于 2 年",
                "3. 认知服务持续通缩，主要经济体\n    出台结构财政与分配转型法案",
            ],
            "bottleneck": "关键卡点：长尾安全与社会契约",
        },
    ]

    xs = [1.5, 26.2, 50.9, 75.6]
    card_w = 22.8

    # 顶部进度连线
    ax.plot([12.9, 87.0], [92.5, 92.5], color=BORDER, linewidth=3.5, zorder=1)
    for idx, st in enumerate(stages):
        cx = xs[idx] + card_w / 2
        ax.scatter([cx], [92.5], s=260, color=st["color"], zorder=3, edgecolors="#FFFFFF", linewidths=2.5)
        if idx < 3:
            ax.annotate(
                "",
                xy=(xs[idx + 1] - 0.3, 47),
                xytext=(xs[idx] + card_w + 0.3, 47),
                arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=1.8),
            )

        # 主卡片背景
        card = FancyBboxPatch(
            (xs[idx], 4), card_w, 82,
            boxstyle="round,pad=0.6,rounding_size=1.8",
            facecolor=CARD_BG, edgecolor=BORDER, linewidth=1.2, zorder=2
        )
        ax.add_patch(card)

        # 顶部色带
        header = FancyBboxPatch(
            (xs[idx], 73), card_w, 13,
            boxstyle="round,pad=0.6,rounding_size=1.8",
            facecolor=st["color"], edgecolor="none", zorder=3
        )
        ax.add_patch(header)

        ax.text(cx, 82.0, st["period"], color="#FFFFFF", fontsize=9.2, fontweight="bold", ha="center", va="center", zorder=4)
        ax.text(cx, 76.2, st["title"], color="#FFFFFF", fontsize=10.5, fontweight="bold", ha="center", va="center", zorder=4)

        # 机制区
        mech_box = FancyBboxPatch(
            (xs[idx] + 1.0, 56.5), card_w - 2.0, 14.0,
            boxstyle="round,pad=0.4,rounding_size=1.0",
            facecolor=st["soft"], edgecolor="none", zorder=3
        )
        ax.add_patch(mech_box)
        ax.text(xs[idx] + 1.8, 69.0, st["mechanism"], color=NAVY, fontsize=8.7, ha="left", va="top", linespacing=1.42, zorder=4)

        # 可观测验证指标
        ax.text(xs[idx] + 1.5, 53.0, "可观测证伪指标", color=st["color"], fontsize=9.3, fontweight="bold", ha="left", va="top", zorder=4)
        y_cursor = 48.0
        for kpi in st["kpis"]:
            ax.text(xs[idx] + 1.5, y_cursor, kpi, color=SLATE, fontsize=8.4, ha="left", va="top", linespacing=1.38, zorder=4)
            y_cursor -= 11.8

        # 底部卡点标签
        foot_box = FancyBboxPatch(
            (xs[idx] + 1.0, 5.8), card_w - 2.0, 5.6,
            boxstyle="round,pad=0.3,rounding_size=0.8",
            facecolor="#F1F5F9", edgecolor="none", zorder=3
        )
        ax.add_patch(foot_box)
        ax.text(cx, 8.6, st["bottleneck"], color=MUTED, fontsize=8.3, fontweight="bold", ha="center", va="center", zorder=4)

    fig.savefig(os.path.join(OUT_DIR, "02_tech_revolution_roadmap.png"))
    plt.close(fig)


# ==============================================================================
# 图 3：五大逆向正相关产业矩阵（象限图 + 评分热力表）
# ==============================================================================
def make_chart_3():
    fig = plt.figure(figsize=(14.8, 7.8))
    add_header_footer(
        fig,
        "图 3：五大逆向正相关产业战略矩阵——市场冷落度 vs AI 物理传导刚性",
        "排除高拥挤度算力与热门核电赛道，聚焦 2025 至 2026 年深度承压但不可绕过的五大物理世界瓶颈",
        "评估维度说明：综合 2025 至 2026 年行业融资/预算/产能出清事实、技术护城河与 AI 下一阶段传导路径进行相对定位（非量化股价预测）"
    )

    # 左子图：战略定位象限气泡图
    ax1 = fig.add_axes([0.055, 0.14, 0.415, 0.68])
    ax1.set_facecolor(CARD_BG)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.spines["left"].set_color(BORDER)
    ax1.spines["bottom"].set_color(BORDER)

    # 高亮右下角“高逆向 + 高传导刚性”黄金区
    gold_zone = FancyBboxPatch((5.2, 6.1), 4.5, 3.65, boxstyle="round,pad=0.1,rounding_size=0.25",
                               facecolor=SOFT_TEAL, edgecolor=TEAL, linewidth=1.2, linestyle="--", alpha=0.45, zorder=1)
    ax1.add_patch(gold_zone)
    ax1.text(5.45, 9.65, "高逆向 + 强刚性核心区", fontsize=9.2, fontweight="bold", color=TEAL, ha="left", va="top")

    # 拥挤区阴影
    crowd_zone = FancyBboxPatch((0.5, 6.5), 3.6, 3.2, boxstyle="round,pad=0.1,rounding_size=0.25",
                                facecolor=SOFT_RED, edgecolor=CORAL, linewidth=1.0, linestyle=":", alpha=0.35, zorder=1)
    ax1.add_patch(crowd_zone)
    ax1.text(0.7, 9.55, "已高度拥挤共识区（剔除）", fontsize=8.8, fontweight="bold", color=CORAL, ha="left", va="top")

    # 拥挤参考点
    crowded = [
        ("头部 GPU 与算力", 1.3, 8.95, 250),
        ("超大云巨头", 2.0, 8.15, 230),
        ("热门核电概念", 2.9, 7.55, 200),
    ]
    for name, x, y, sz in crowded:
        ax1.scatter(x, y, s=sz, color="#94A3B8", alpha=0.7, edgecolors=SLATE, linewidths=1.0, zorder=3)
        ax1.text(x, y - 0.36, name, fontsize=8.3, color=MUTED, ha="center", va="top")

    # 五大逆向核心赛道
    sectors = [
        ("1. 生命科学仪器\n    与仿生验证", 7.2, 9.05, 520, BLUE, (-0.1, -0.45)),
        ("2. 精细化工与特种\n    材料工艺放大", 8.9, 8.05, 440, TEAL, (-0.25, -0.46)),
        ("3. 非锂长时储能\n    与出清储能链", 8.75, 8.95, 490, AMBER, (0.0, 0.42)),
        ("4. 工业机器视觉\n    与多物理仿真", 6.1, 8.25, 460, PURPLE, (0.0, -0.46)),
        ("5. 农业生物科技\n    与精准农机", 8.1, 6.95, 420, "#059669", (0.0, -0.46)),
    ]
    for name, x, y, sz, c, offset in sectors:
        ax1.scatter(x, y, s=sz, color=c, alpha=0.88, edgecolors="#FFFFFF", linewidths=2.0, zorder=4)
        ax1.text(x + offset[0], y + offset[1], name, fontsize=8.3, fontweight="bold", color=NAVY, ha="center", va="center", linespacing=1.22, zorder=5)

    ax1.set_xlim(0.2, 10.1)
    ax1.set_ylim(5.6, 10.0)
    ax1.set_xlabel("2025 至 2026 年市场冷落 / 悲观承压度（越高越逆向）", fontsize=9.5, color=SLATE, labelpad=8)
    ax1.set_ylabel("下一阶段 AI 革命物理传导刚性", fontsize=9.5, color=SLATE, labelpad=8)
    ax1.set_title("A. 赛道拥挤度与 AI 物理传导刚性象限", fontsize=11.8, fontweight="bold", color=NAVY, loc="left", pad=10)
    ax1.grid(True, color=GRID, linestyle="-", linewidth=0.7)
    ax1.set_axisbelow(True)

    # 右子图：五维结构评分热力表
    ax2 = fig.add_axes([0.585, 0.14, 0.385, 0.62])
    ax2.set_facecolor(CARD_BG)

    row_labels = [
        "生命科学仪器\n与仿生验证",
        "特种材料与\n工艺放大",
        "非锂长时储能\n与储能链",
        "工业视觉与\n多物理仿真",
        "农业生物科技\n与精准农机",
    ]
    col_labels = ["市场\n冷落度", "AI 需求\n弹性", "供给\n刚性", "短期催化\n可见度", "陷阱\n风险"]
    # 1 到 5 分相对定性评分（陷阱风险越高表示越需谨慎）
    scores = np.array([
        [4.2, 4.8, 4.9, 4.0, 3.2],
        [4.8, 4.3, 4.5, 3.3, 4.0],
        [4.6, 4.7, 4.2, 3.8, 4.5],
        [3.6, 4.5, 4.6, 4.3, 3.0],
        [4.5, 3.9, 4.7, 3.0, 3.8],
    ])

    im = ax2.imshow(scores, cmap="YlGnBu", aspect="auto", vmin=2.0, vmax=5.2)
    ax2.set_xticks(np.arange(len(col_labels)))
    ax2.set_yticks(np.arange(len(row_labels)))
    ax2.set_xticklabels(col_labels, fontsize=9.3, color=NAVY, fontweight="bold")
    ax2.set_yticklabels(row_labels, fontsize=9.3, color=NAVY, fontweight="bold")
    ax2.xaxis.tick_top()

    for i in range(scores.shape[0]):
        for j in range(scores.shape[1]):
            val = scores[i, j]
            txt_color = "#FFFFFF" if val >= 4.2 else NAVY
            suffix = " / 5" if j < 4 else " 警示"
            ax2.text(j, i, f"{val:.1f}", ha="center", va="center", color=txt_color, fontsize=11, fontweight="bold")

    # 白色网格分隔
    ax2.set_xticks(np.arange(-0.5, len(col_labels), 1), minor=True)
    ax2.set_yticks(np.arange(-0.5, len(row_labels), 1), minor=True)
    ax2.grid(which="minor", color="#FFFFFF", linestyle="-", linewidth=3)
    ax2.tick_params(which="minor", bottom=False, left=False, top=False)
    for spine in ax2.spines.values():
        spine.set_visible(False)

    ax2.set_title("B. 五维定性评分热力表（1 至 5 分）", fontsize=11.8, fontweight="bold", color=NAVY, loc="left", pad=34)

    fig.savefig(os.path.join(OUT_DIR, "03_contrarian_sectors_matrix.png"))
    plt.close(fig)


# ==============================================================================
# 图 4：美股 11 家真逆向观察标的深度回调与分层风险图谱
# ==============================================================================
def make_chart_4():
    fig = plt.figure(figsize=(15.0, 8.2))
    add_header_footer(
        fig,
        "图 4：美股 11 家经核验逆向观察标的回调深度与风险分层图谱（2026 年 12 月初）",
        "已剔除退市/收购标的 ANSS、AES、PTC 及高位强势股 STX、TMO、DHR、CRL；仅保留正常上市且真实承压标的",
        "数据来源：2026 年 12 月初 NYSE/NASDAQ 公开行情、Macrotrends、Morningstar 与 2026 Q3 季报摘要。仅供产业研究，不构成任何投资建议"
    )

    # 左子图：距 52 周高点精确回调幅度条形图
    ax1 = fig.add_axes([0.16, 0.13, 0.39, 0.71])
    ax1.set_facecolor(CARD_BG)
    for spine in ["top", "right"]:
        ax1.spines[spine].set_visible(False)
    for spine in ["left", "bottom"]:
        ax1.spines[spine].set_color(BORDER)

    # (Ticker, Name, Current, 52wHigh, Drawdown%, TierColor)
    stocks = [
        ("FLNC  Fluence 储能", 5.19, 33.51, -84.5, CORAL),
        ("ENPH  Enphase 电力电子", 21.50, 72.33, -70.3, CORAL),
        ("ALB   Albemarle 锂矿", 84.76, 221.00, -61.6, AMBER),
        ("IPGP  IPG 工业激光", 66.00, 155.82, -57.6, AMBER),
        ("PACB  PacBio 长读长测序", 1.68, 3.44, -51.2, CORAL),
        ("CTVA  Corteva 植保分拆后", 8.17, 14.62, -44.1, AMBER),
        ("TXG   10x 单细胞组学", 60.79, 102.81, -40.9, AMBER),
        ("RXRX  Recursion AI 制药", 3.14, 5.24, -40.1, CORAL),
        ("CE    Celanese 特种材料", 47.49, 70.70, -32.8, AMBER),
        ("SDGR  Schrodinger 物理引擎", 23.54, 34.00, -30.8, CORAL),
        ("SNPS  Synopsys EDA+仿真", 406.45, 539.48, -24.7, TEAL),
    ]

    y = np.arange(len(stocks))[::-1]
    dd = [abs(s[3]) for s in stocks]
    cols = [s[4] for s in stocks]
    names = [s[0] for s in stocks]

    ax1.barh(y, dd, height=0.62, color=cols, alpha=0.88)
    for i, s in enumerate(stocks):
        ax1.text(abs(s[3]) + 1.4, y[i], f"-{abs(s[3]):.1f}%  (现 {s[1]:.2f} / 高 {s[2]:.2f} 美元)",
                 va="center", ha="left", fontsize=8.1, color=NAVY, fontweight="bold")

    ax1.set_yticks(y)
    ax1.set_yticklabels(names, fontsize=9.0, color=NAVY, fontweight="bold")
    ax1.set_xlim(0, 146)
    ax1.set_xlabel("较 52 周最高点回调幅度（%）", fontsize=9.5, color=SLATE, labelpad=8)
    ax1.set_title("A. 2026 年 12 月初回调深度排行", fontsize=11.8, fontweight="bold", color=NAVY, loc="left", pad=10)
    ax1.xaxis.grid(True, color=GRID, linestyle="-", linewidth=0.7)
    ax1.set_axisbelow(True)

    # 图例
    p1 = mpatches.Patch(color=TEAL, label="稳健核心底座型")
    p2 = mpatches.Patch(color=AMBER, label="周期反转博弈型")
    p3 = mpatches.Patch(color=CORAL, label="高弹性重组/二元风险型")
    ax1.legend(handles=[p1, p2, p3], loc="lower right", frameon=True, facecolor="#FFFFFF", edgecolor=BORDER, fontsize=8.3)

    # 右子图：三层分层风险与核心验证信号可视化卡片表
    ax2 = fig.add_axes([0.585, 0.13, 0.39, 0.71])
    ax2.set_xlim(0, 100)
    ax2.set_ylim(0, 100)
    ax2.axis("off")
    ax2.set_title("B. 风险分层与核心拐点追踪表", fontsize=11.8, fontweight="bold", color=NAVY, loc="left", pad=10)

    tiers = [
        {
            "y": 69, "h": 28, "c": TEAL, "soft": SOFT_TEAL,
            "title": "第一层：稳健底座型（现金流厚、护城河极深）",
            "tickers": "代表标的：SNPS（并购 Ansys 整合期）  |  补充观察：ILMN（回调 32% 趋稳）",
            "body": "核心逻辑：全球极少数卡位芯片设计、多物理场仿真或临床测序底层标准。\n关键拐点信号：Ansys 协同毛利率抬升、设计 IP 增速企稳于双位数、对华管制风险消化。"
        },
        {
            "y": 36, "h": 29, "c": AMBER, "soft": SOFT_AMBER,
            "title": "第二层：周期反转博弈型（行业出清、现金流修复中）",
            "tickers": "代表标的：ALB、TXG、CE、IPGP、CTVA",
            "body": "核心逻辑：受锂价、化工、学术经费或拉美农业周期压制，但产能出清与 AI 增量已现。\n关键拐点信号：ALB 产能出清后锂价止跌；TXG 耗材恢复两位数增长；IPGP 毛利反弹；\nCE 负债率持续下降且高端 LCP 放量；CTVA 分拆后巴西定价企稳。"
        },
        {
            "y": 2, "h": 30, "c": CORAL, "soft": SOFT_RED,
            "title": "第三层：高弹性二元 / 重组型（极度悲观、陷阱风险高）",
            "tickers": "代表标的：FLNC、ENPH、RXRX、PACB、SDGR",
            "body": "核心逻辑：技术或订单弹性极大，如 FLNC 89 亿美元在手订单、ENPH 800V 固态变压器，\n但伴随严重执行失误、烧钱或三期临床二元失败风险。\n关键拐点信号：FLNC 订单能否转正毛利；PACB 现金流止血；RXRX 三期临床读数。"
        },
    ]

    for t in tiers:
        box = FancyBboxPatch((0.5, t["y"]), 99, t["h"], boxstyle="round,pad=0.5,rounding_size=1.8",
                             facecolor=CARD_BG, edgecolor=t["c"], linewidth=1.4)
        ax2.add_patch(box)
        bar = FancyBboxPatch((0.5, t["y"] + t["h"] - 7.2), 99, 7.2, boxstyle="round,pad=0.5,rounding_size=1.8",
                             facecolor=t["c"], edgecolor="none")
        ax2.add_patch(bar)
        ax2.text(3.0, t["y"] + t["h"] - 3.6, t["title"], color="#FFFFFF", fontsize=9.2, fontweight="bold", va="center")
        ax2.text(3.0, t["y"] + t["h"] - 10.6, t["tickers"], color=t["c"], fontsize=8.6, fontweight="bold", va="top")
        ax2.text(3.0, t["y"] + t["h"] - 15.2, t["body"], color=SLATE, fontsize=8.2, va="top", linespacing=1.42)

    fig.savefig(os.path.join(OUT_DIR, "04_us_contrarian_stocks_dashboard.png"))
    plt.close(fig)


# ==============================================================================
# 图 5：2025 至 2026 年劳动力市场实证全景与个人生态位重构
# ==============================================================================
def make_chart_5():
    fig = plt.figure(figsize=(15.0, 8.0))
    add_header_footer(
        fig,
        "图 5：2025 至 2026 年 AI 劳动力市场权威实证全景与个人生态位迁移策略",
        "宏观未见瞬间大规模失业，但初级入口萎缩 19%、技能溢价跃升 56% 与资深开发者效率幻觉并存",
        "数据来源：PwC Global AI Jobs Barometer、Anthropic Economic Index (2025-2026)、Stanford Digital Economy Lab (2026.08)、METR RCT (2025)、丹麦全国登记研究"
    )

    # 左子图：正负双向实证数据对比图
    ax1 = fig.add_axes([0.20, 0.14, 0.34, 0.70])
    ax1.set_facecolor(CARD_BG)
    for spine in ["top", "right"]:
        ax1.spines[spine].set_visible(False)
    for spine in ["left", "bottom"]:
        ax1.spines[spine].set_color(BORDER)

    metrics = [
        "PwC：AI 技能平均薪资溢价",
        "Anthropic：职业任务 AI 渗透率",
        "METR：开发者主观感知提速",
        "Anthropic：熟练用户成功率增益",
        "丹麦全国数据：平均工时节省",
        "斯坦福：22至25岁高暴露就业缺口",
        "METR：资深开发者实测速度变化",
    ]
    vals = [56.0, 49.0, 20.0, 10.0, 2.8, -19.0, -19.0]
    mcols = [TEAL, BLUE, AMBER, BLUE, "#64748B", CORAL, CORAL]

    y = np.arange(len(metrics))[::-1]
    ax1.axvline(0, color=NAVY, linewidth=1.2)
    ax1.barh(y, vals, height=0.58, color=mcols, alpha=0.88)

    for i, v in enumerate(vals):
        if v >= 0:
            ax1.text(v + 1.5, y[i], f"+{v:.1f}%" if i != 1 else f"{v:.0f}%", va="center", ha="left", fontsize=9.2, fontweight="bold", color=NAVY)
        else:
            ax1.text(v - 1.5, y[i], f"{v:.1f}%", va="center", ha="right", fontsize=9.2, fontweight="bold", color=CORAL)

    ax1.set_yticks(y)
    ax1.set_yticklabels(metrics, fontsize=9.0, color=NAVY, fontweight="bold")
    ax1.set_xlim(-32, 70)
    ax1.set_xlabel("实证观测变化幅度或比例（%）", fontsize=9.5, color=SLATE, labelpad=8)
    ax1.set_title("A. 权威实证数据：宏观平稳下的微观撕裂", fontsize=11.5, fontweight="bold", color=NAVY, loc="left", pad=10)
    ax1.xaxis.grid(True, color=GRID, linestyle="-", linewidth=0.7)
    ax1.set_axisbelow(True)

    # 重点标注 METR 认知错觉反差
    ax1.annotate(
        "警惕感知错位：实测慢 19%\n但开发者误以为快了 20%",
        xy=(-19.0, 0), xytext=(12, 0.35),
        fontsize=8.2, fontweight="bold", color=CORAL,
        bbox=dict(boxstyle="round,pad=0.35", facecolor=SOFT_RED, edgecolor=CORAL, lw=1.0),
        arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.3),
    )

    # 右子图：撤离通缩区 -> 占领五大稀缺瓶颈可视化架构图
    ax2 = fig.add_axes([0.575, 0.14, 0.395, 0.70])
    ax2.set_xlim(0, 100)
    ax2.set_ylim(0, 100)
    ax2.axis("off")
    ax2.set_title("B. 个体战略迁移：撤离通缩位，占领五大稀缺瓶颈", fontsize=11.5, fontweight="bold", color=NAVY, loc="left", pad=10)

    # 顶部警示框：急速通缩能力层
    red_box = FancyBboxPatch((0.5, 76), 99, 22, boxstyle="round,pad=0.5,rounding_size=1.8",
                             facecolor=SOFT_RED, edgecolor=CORAL, linewidth=1.3)
    ax2.add_patch(red_box)
    ax2.text(3.0, 94.5, "撤离区：边际成本趋零的三类纯屏幕加工位", color=CORAL, fontsize=9.5, fontweight="bold", va="top")
    ax2.text(3.0, 88.2, "1. 常规文案、脚手架编码、基础翻译与财报摘要\n2. 目标明确、规则封闭、可自动评分的考试型脑力解题\n3. 脱离一线异常且不担业务结果责任的纯流程传声筒中层",
             color=SLATE, fontsize=8.3, va="top", linespacing=1.42)

    # 迁移箭头
    ax2.annotate("", xy=(7, 68.5), xytext=(7, 75.2), arrowprops=dict(arrowstyle="-|>", color=TEAL, lw=2.8))
    ax2.text(11, 71.8, "岗位三问自检：有物理/专有数据入口？有签字兜底权？直面非标客户？", color=TEAL, fontsize=8.1, fontweight="bold", va="center")

    # 下方五大稀缺瓶颈卡片
    bottlenecks = [
        ("1. 问题定义与品味判别", "把模糊诉求写成清晰任务规格书，在约束下做不可量化的取舍", BLUE),
        ("2. 物理操作与一线实测", "非标现场处置、湿实验、设备运维与一手真实数据采集", TEAL),
        ("3. 证伪审计与法律兜底", "三分钟定位 AI 幻觉与偷换概念，承担医疗/工程/合规终审责任", CORAL),
        ("4. 跨学科翻译与系统整合", "打通两门以上专业语言，把 AI 嵌入真实行业流程与组织", PURPLE),
        ("5. 高密度信任与声誉抵押", "复杂利益谈判、线下教育照护与长期 B2B 人格信用背书", AMBER),
    ]
    y_b = 56.5
    for title, desc, c in bottlenecks:
        b_box = FancyBboxPatch((0.5, y_b), 99, 10.6, boxstyle="round,pad=0.35,rounding_size=1.2",
                               facecolor=CARD_BG, edgecolor=BORDER, linewidth=1.0)
        ax2.add_patch(b_box)
        stripe = FancyBboxPatch((0.5, y_b), 2.2, 10.6, boxstyle="round,pad=0.2,rounding_size=0.6",
                                facecolor=c, edgecolor="none")
        ax2.add_patch(stripe)
        ax2.text(4.8, y_b + 7.2, title, color=NAVY, fontsize=9.2, fontweight="bold", va="center")
        ax2.text(4.8, y_b + 3.0, desc, color=SLATE, fontsize=8.1, va="center")
        y_b -= 13.5

    fig.savefig(os.path.join(OUT_DIR, "05_labor_market_and_human_strategy.png"))
    plt.close(fig)


if __name__ == "__main__":
    make_chart_1()
    make_chart_2()
    make_chart_3()
    make_chart_4()
    make_chart_5()
    print("All 5 charts generated successfully in:", OUT_DIR)
