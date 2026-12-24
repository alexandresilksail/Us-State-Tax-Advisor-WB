---
last_verified: 2026-12-16
review_by: 2027-03-16
watch: "跨州规则（互惠、抵免、来源认定、关联门槛、分摊）的上位法变动；SSTVD 规则已由官方公告发布，详见 interstate/data/sstvd.yaml；参与州名单可变，须按官方页现查"
---

# Interstate — Sales-Tax Nexus（销售税经济联结通用框架）

本文件只讲 Wayfair 之后的经济联结通用框架、SST 成员查询与市场平台法通用概念，**不写任何州的门槛数字**——门槛按州与税年现查。

## 1. Wayfair 之后的框架

- 2018 年 **South Dakota v. Wayfair** 后，各州可要求**无实体存在**的远程卖家在达到本州**经济联结（economic nexus）**门槛时登记并征收销售/使用税。来源：https://streamlinedsalestax.org/for-businesses/remote-seller-faqs
- 门槛通常以"**销售额金额** 和/或 **交易笔数**"衡量，各州阈值、计算期间与生效日不同，须按州现查。
- 有实体存在（办公室、库存、员工等）的卖家，原有的物理联结义务不因 Wayfair 而改变。

## 2. Streamlined Sales Tax（SST）成员资格查询

- SST 是各州自愿统一销售税定义与登记的机制；成员州可通过 **SSTRS**（Streamlined Sales Tax Registration System）一站式登记。
- **成员资格不在此手写名单**。唯一数据源是 `references/jurisdictions.yaml` 每个辖区的 `sst_status`（`full` / `associate` / `none`，附官方来源与 `verified`）。回答某辖区是否 SST 成员时：
  1. 读该辖区 `sst_status`；
  2. 输出时写明"据 SST 官方名单（访问日）"，并给出 `sst_status.source`；
  3. `verified: false` 的项须标"待核实"，只作线索不作结论。
- 生成口径：按注册表 `sst_status` 汇总即可——full 名单、associate 名单、none 名单都由注册表生成，新增辖区登记后自动纳入，无需改本文件。
- 查询入口：https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs （Full / Associate Member States 官方列表）；远程卖家门槛总表：https://streamlinedsalestax.org/for-businesses/remote-seller-faqs

### SST 2027 有限回溯自愿披露计划（SSTVD）— 规则已发布，名单待现场核验

- **官方公告正文已取得**（访问 2026-12-16）：SST 理事会于 2026-10-27 公告，项目窗口 2027-01-01 至 2027-12-31；一份申请可覆盖多个参与州；回溯期、罚款与滞纳申报费豁免、申报与缴款期限、资格条件均以 `interstate/data/sstvd.yaml` 为唯一数据源，本文件不复制具体数值。公告：https://www.streamlinedsalestax.org/news-details/2026/10/27/streamlined-sales-tax-governing-board-announces-2027-voluntary-disclosure-program-for-remote-sellers
- **参与状态与成员资格分层**：SST full 成员可自愿选择不参加；不得从 `jurisdictions.yaml` 的 `sst_status` 推断某州是否参加 SSTVD。参与州名单、回溯期与过渡规则均见 `interstate/data/sstvd.yaml`。
- **名单未取得官方正文**：SST 官方 FAQ 页正文为折叠式，本轮只取得章节标题，未读出参与州名单；`sstvd.yaml` 中按二级来源记录的名单标 `verified: false`，只能作线索。回答时必须指向 SST 官方页现查，不得写成已核实结论；名单在 2027 年内可变（含迟后加入）。
- **不得混淆**：SSTVD 不替代各州独立的 VDA 规则；资格逐州判断；不可匿名申请；税款与利息不自动豁免。未列入名单的州不等于"不参加"。

## 3. 市场平台法（marketplace facilitator laws）通用概念

- 多数州规定：**市场平台（marketplace facilitator）** 对通过其平台成交的第三方卖家销售负有代收代缴义务；卖家自身的登记义务视州法而定，通常有"平台已代收则卖家豁免该部分"的安排。
- 平台卖家的登记义务、豁免范围、平台与卖家的责任划分**因州而异**，须按州官方现查。
- 常见易错：把"平台已代收"当作"卖家在所有州都无需登记"——各州对平台卖家仍有单独的登记/申报要求。

## 4. 与联邦/州层的分层

- 联邦层：如涉及跨州贸易的宪法 Commerce Clause 讨论，属联邦法律背景，非州规则。
- 州层：经济联结门槛、市场平台法、SST 成员资格均属州层。
- 地方层：部分州的地方销售税附加（见各州 `local_layer` 与地方层文件）另有登记与征收规则。

## 使用规则

- 回答必须指明：该州是否 SST 成员（据官方名单）、门槛按税年现查、是否有市场平台法。
- 不得给出任何州的具体门槛金额或交易笔数——一律"按州与税年现查"并给官方入口。
- 涉及多州登记的，按州逐一核对，不用一州门槛代替另一州。
