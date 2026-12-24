# 🏪 AI Shop Site Evaluator（AI 实体店开店选址评估与生死账沙盘 Skill）

> **随手截一张高德/百度地图红框点位图，AI 自动穿透周边 500m 小区房价户数、大商场“灯下黑虹吸陷阱”与同行咽喉卡位，算出 11 大细分业态红黑评分榜、精确到个位数的每日保本单量（UE 生死账），并一键生成「交互式商业算账沙盘 HTML + 标准四表 Excel」！**

[![License: MIT](https://img.shields.io/badge/License-MIT-emerald.svg)](LICENSE)
[![Zero Dependencies](https://img.shields.io/badge/Python_Dependencies-Zero_(Stdlib_Only)-38bdf8.svg)](skills/shop-site-evaluator/scripts/build_site_deliverables.py)
[![Agent Skill](https://img.shields.io/badge/Agent_Skill-Claude_Code_%7C_Antigravity_%7C_Cursor_%7C_Codex-f59e0b.svg)](skills/shop-site-evaluator/SKILL.md)

🌐 **免安装在线交互 Demo（点击直接体验「杭州西溪·双龙街239号」3D 实景沙盘与实时回本算账滑块）**：  
👉 **[https://wheng5607-cloud.github.io/ai-shop-site-evaluator/](https://wheng5607-cloud.github.io/ai-shop-site-evaluator/)**

---

## ⚡ 为什么做这个开源 Skill？

90% 第一次开实体店亏掉三五十万血汗钱的人，不是死在不努力，而是**签合同前根本没算过真正的“选址生死账”**：
- 以为**离 15 万㎡大商场（如龙湖天街/万达）只有 180 米能蹭流量**，结果晚间和周末客流被大商场吹着空调抽得干干净净（**灯下黑虹吸陷阱**）；
- 以为**马路对面是 5 万/㎡ 的豪宅就能开水果店**，没看见小区真正步行回家的侧门早被「鲜丰水果」卡死，门前严管禁停根本没人拎 5 斤大西瓜横穿马路；
- 以为**写字楼底商午市爆满就能开 160㎡ 中餐馆**，忽略了国企商办楼严控重油烟排烟、写字楼中央空调周末停机，陷入“一周只赚工作日中午 75 分钟一顿饭，却付 7 天房租人工”的死局。

本项目将一线商业选址总监的 **「五维选址量化评分体系 + 1/3 租金差反虹吸定律 + 单店 UE 保本生死账模型」** 封装成了一个**零第三方 Python 依赖**的通用开源 `SKILL.md`：

| 输入：仅一张无门牌的高德红框截图 | 输出：街区实景还原 + 四时段潮汐沙盘 + 实时盈亏算账器 |
| :---: | :---: |
| ![高德原始红框截图](docs/amap_raw.jpg) | ![街区实景航拍还原](docs/aerial_block.jpg) |

---

## 🚀 三种零门槛使用方式（覆盖开发者与纯商业老板）

### 方式一：AI Agent 一行命令安装（推荐：Antigravity / Claude Code / Cursor / Codex / Windsurf）

**方法 A（通过 `skills` CLI 一键安装）：**
```bash
npx skills add wheng5607-cloud/ai-shop-site-evaluator
```

**方法 B（直接克隆挂载到本机全局 Skills 目录，零配置即插即用）：**
```bash
git clone https://github.com/wheng5607-cloud/ai-shop-site-evaluator.git
mkdir -p ~/.agents/skills
cp -R ai-shop-site-evaluator/skills/shop-site-evaluator ~/.agents/skills/
```

安装完成后，直接在你的 Agent 对话框里**拖入任意街角的高德/百度地图截图（画个红框标出铺位）**，输入：
> `帮我评估下红框这个位置盘下来开什么店赚钱、开什么店必亏？算清楚面积、评分和保本单量，并生成交互沙盘网页和Excel算账表。`

Agent 会自动联网穿透周边真实小区房价与竞品分布，并调用内置零依赖脚本吐出全套交付物！

---

### 方式二：完全不懂代码的实体店老板 —— 网页版「超级提示词」直用

如果你不写代码，直接点击下方展开**复制整段提示词**，连同你的**高德地图红框截图**一起发给 **Gemini / ChatGPT / Kimi / 豆包（开启联网搜索）**，即可直接获得 80% 功力的深度选址红黑榜与保本生死账：

<details>
<summary>👉 <b>点击展开：复制《实体店选址避坑与生死账超级 Prompt》（免安装网页直用版）</b></summary>

```markdown
你现在是一位拥有15年一线商业地产选址与连锁单店财务（UE）实战经验的选址总监。请看我上传的地图截图红框点位（及我补充的租金/面积信息），开启联网搜索核验真实周边地标数据，严禁说正确的废话，按以下5步帮我算透生死账：

1. 【精准落位与500米四大客仓摸底】
识别红框所在精确交叉路口、对应物业楼盘名与性质（商办写字楼底商/住宅社区底商）、市场参考日租金（元/㎡/天）。盘清500米内：①小区名称、户数、二手房均价与归家真实动线；②写字楼园区办公人数（标注周末断崖比例）；③学校幼儿园/书店/地铁口距离；④现存连锁竞品咽喉卡位情况。

2. 【三大致命隐形陷阱排雷】
- 大商场灯下黑虹吸排查：400米内是否有大型购物中心？哪些业态会被商场吸干？如何利用“1/3街铺房租差”做高净值客群讨厌进商场的错位生意？
- 道路禁停与顺路性排查：门前是否机非隔离禁停？是否逆回家动线？
- 物业硬伤预警：排烟明火限制、写字楼中央空调晚间及周末停机风险、上下水与电力增容要求。

3. 【10+细分业态五维加权打分榜（百分制）】
覆盖：社区水果生鲜、传统中餐正餐、大众奶茶快咖、无明火精品烘焙咖啡轻食、日咖夜酒Bistro、传统200㎡大美容院、65-85㎡预约制科技美肤+头皮SPA工作室、儿童视光/阅读素养空间、24h私享商务茶室、精品宠物洗护等。
按「客群匹配25% + 动线截流20% + 抗商场虹吸20% + 物业适配15% + 坪效回本20%」逐项打分并排序，明确判决【稳赚推荐】或【半年必亏】。

4. 【五类代表门店单店UE生死账对比表】
对Top 1首选、Top 2备选、餐饮唯一活路，以及2个必亏反面业态（如水果店、重餐饮），逐项列出：建议黄金面积(㎡)、前期总投入、月房租物业、月人工水电投流、月固定总成本、扣除烂果损耗/耗材提成后的真实边际毛利率、日保本营业额、日保本客单数（精确到0.1单/天）、稳态月净利与预计回本周期。

5. 【首选方案空间平面配比与30天冷启动SOP】
给出最优面积的功能分区配比、全天分时段客流接力策略、周边异业零成本引流打法及签合同前必查的5条保命清单。
```

</details>

---

### 方式三：命令行一键将 JSON 数据包生成「四表 Excel + 交互算账沙盘 HTML」

本仓库内置的交付物生成引擎**仅使用 Python 3 标准库**（无需 `pip install openpyxl` 或 `pandas`）：

```bash
python3 skills/shop-site-evaluator/scripts/build_site_deliverables.py \
  --input examples/hangzhou-xixi-shuanglong239/04-选址评估结构化数据包.json \
  --out-dir ./output_demo \
  --prefix "杭州双龙街239号"
```

---

## 📂 仓库目录结构与完整实测标杆案例

```text
ai-shop-site-evaluator/
├── docs/                                         # 在线交互沙盘 Demo（GitHub Pages 静态站点）
│   ├── index.html                                # 双龙街239号 3D实景商业沙盘与实时回本算账器
│   ├── amap_raw.jpg                              # 输入：高德原始红框截图
│   └── aerial_block.jpg                          # 输出：45°无人机街区实景三维还原图
├── examples/
│   └── hangzhou-xixi-shuanglong239/              # 杭州西湖区双龙街239号完整实测产出包
│       ├── 01-选址深度评估与经营策略报告.md
│       ├── 02-十一大细分业态评分与生死判决表.csv
│       ├── 03-十大业态评分与单店UE投资回报测算表.xlsx
│       ├── 04-选址评估结构化数据包.json
│       └── 05-街区实景还原视频分镜与口播讲解稿.md
└── skills/
    └── shop-site-evaluator/                      # 核心通用 Agent Skill
        ├── SKILL.md                              # 选址总监6步SOP、五维评分公式与单店UE生死账规程
        ├── templates/sandbox_template.html       # 通用交互式商业沙盘与实时算账 HTML 模板
        └── scripts/
            ├── build_site_deliverables.py        # 零依赖生成四表 .xlsx + .csv + 交互 .html
            └── render_explainer_video.py         # 可选 FFmpeg 1080p 实景讲解视频合成引擎
```

---

## 📄 开源协议

本项目基于 [MIT License](LICENSE) 免费开源，欢迎自由使用、修改与二创分享。
