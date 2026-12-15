---
last_verified: 2026-12-11
review_by: 2027-12-11
watch: "跨州规则（互惠、抵免、来源认定、关联门槛、分摊）的上位法变动；SST 2027 Voluntary Disclosure Program（SSTVD）自 2027-01-01 窗口开启——细节待官方细则发布后写入，本版只登记存在性"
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

### 2027 SST Voluntary Disclosure Program（SSTVD）— 观察项

- SST 理事会已公告 **2027 Voluntary Disclosure Program for Remote Sellers**，官方称 2027 窗口开启；公告见 https://www.streamlinedsalestax.org/ （News / Public Notices，访问 2026-12-15）。
- **本版只登记存在性与大致时点（2027-01-01 起）**。参与州名单、回溯年限、豁免条件、申请窗口等细节**尚未取得官方细则正文**，不得据此给结论；回答涉及 VDA 时按"待官方细则"处理并指向 SST 官网。
- 细节核实后须同步更新本段 `watch` 与注册表相关辖区条目。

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
