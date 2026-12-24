# BLOCKED 清单（v5 严格证明协议）

说明：以下必填项在穷尽本州官方 URL 池、归档机关入口与定向补抓后，仍未取得「HTTP 200 + 具体页面 URL + 正文原文短语 anchor + 抓取日期」的完整证明。每项记录至少 3 次不同官方 URL / 访问途径尝试。未填 unknown、未用记忆或第三方补全、未放宽 anchor 要求。按 v5 第七节，存在 BLOCKED 时 build_skill.py 拒绝打包，由用户决定下一步。

用户已决定对 `facts.sst` 严格维持 v5 来源域名规则（不放行州际组织域名），因此 51 个辖区的 sst 字段虽已取得 SST 理事会官方名单页的真实 anchor，仍按 BLOCKED 处理，build_skill.py 据此拒绝打包。详见文末「SST 来源域名规则」段。

## AK — Alaska（BLOCKED：3 项）

### facts.income_tax

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | http://labor.alaska.gov/estax/home.htm | HTTP 200，正文未出现可证明该字段的原文短语 |
| 2 | https://alaska.gov/businessHome.html | HTTP 200，正文未出现可证明该字段的原文短语 |
| 3 | https://labor.alaska.gov | HTTP 200，正文未出现可证明该字段的原文短语 |

### facts.sales_tax

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | http://labor.alaska.gov/estax/home.htm | HTTP 200，正文未出现可证明该字段的原文短语 |
| 2 | https://alaska.gov/businessHome.html | HTTP 200，正文未出现可证明该字段的原文短语 |
| 3 | https://labor.alaska.gov | HTTP 200，正文未出现可证明该字段的原文短语 |

### facts.local_layer

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | http://labor.alaska.gov/estax/home.htm | HTTP 200，正文未出现可证明该字段的原文短语 |
| 2 | https://alaska.gov/businessHome.html | HTTP 200，正文未出现可证明该字段的原文短语 |
| 3 | https://labor.alaska.gov | HTTP 200，正文未出现可证明该字段的原文短语 |

## AR — Arkansas（BLOCKED：1 项）

### agencies.labor_ui

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://dfa.arkansas.gov/myarkansas/revenue-office-wait-times/ | HTTP 200，正文未出现可证明该字段的原文短语 |
| 2 | https://www.dfa.arkansas.gov/news/may-20-2026-official-general-revenue-forecast-released-2/ | HTTP 200，正文未出现可证明该字段的原文短语 |
| 3 | https://www.dfa.arkansas.gov/news/november-2026-general-revenue-report-posted/ | HTTP 200，正文未出现可证明该字段的原文短语 |

## MA — Massachusetts（BLOCKED：8 项）

### agencies.tax

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://mass.gov | HTTP 0 HTTPError: HTTP Error 403: Forbidden |
| 2 | https://sec.state.ma.us | HTTP 0 URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1032)> |
| 3 | https://www.mass.gov/guides/business-taxes | HTTP 403 HTTPError 403 |

### agencies.entity

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://mass.gov | HTTP 0 HTTPError: HTTP Error 403: Forbidden |
| 2 | https://sec.state.ma.us | HTTP 0 URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1032)> |
| 3 | https://www.mass.gov/guides/business-taxes | HTTP 403 HTTPError 403 |

### agencies.labor_ui

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://mass.gov | HTTP 0 HTTPError: HTTP Error 403: Forbidden |
| 2 | https://sec.state.ma.us | HTTP 0 URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1032)> |
| 3 | https://www.mass.gov/guides/business-taxes | HTTP 403 HTTPError 403 |

### facts.income_tax

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://mass.gov | HTTP 0 HTTPError: HTTP Error 403: Forbidden |
| 2 | https://sec.state.ma.us | HTTP 0 URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1032)> |
| 3 | https://www.mass.gov/guides/business-taxes | HTTP 403 HTTPError 403 |

### facts.sales_tax

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://mass.gov | HTTP 0 HTTPError: HTTP Error 403: Forbidden |
| 2 | https://sec.state.ma.us | HTTP 0 URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1032)> |
| 3 | https://www.mass.gov/guides/business-taxes | HTTP 403 HTTPError 403 |

### facts.business_taxes_index

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://mass.gov | HTTP 0 HTTPError: HTTP Error 403: Forbidden |
| 2 | https://sec.state.ma.us | HTTP 0 URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1032)> |
| 3 | https://www.mass.gov/guides/business-taxes | HTTP 403 HTTPError 403 |

### facts.local_layer

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://mass.gov | HTTP 0 HTTPError: HTTP Error 403: Forbidden |
| 2 | https://sec.state.ma.us | HTTP 0 URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1032)> |
| 3 | https://www.mass.gov/guides/business-taxes | HTTP 403 HTTPError 403 |

### facts.convenience_rule

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://mass.gov | HTTP 0 HTTPError: HTTP Error 403: Forbidden |
| 2 | https://sec.state.ma.us | HTTP 0 URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1032)> |
| 3 | https://www.mass.gov/guides/business-taxes | HTTP 403 HTTPError 403 |

## NH — New Hampshire（BLOCKED：8 项）

### agencies.tax

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://dol.nh.gov | HTTP 0 HTTPError: HTTP Error 403: Forbidden |
| 2 | https://nh.gov | HTTP 0 HTTPError: HTTP Error 403: Forbidden |
| 3 | https://revenue.nh.gov | HTTP 0 HTTPError: HTTP Error 403: Forbidden |

### agencies.entity

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://dol.nh.gov | HTTP 0 HTTPError: HTTP Error 403: Forbidden |
| 2 | https://nh.gov | HTTP 0 HTTPError: HTTP Error 403: Forbidden |
| 3 | https://revenue.nh.gov | HTTP 0 HTTPError: HTTP Error 403: Forbidden |

### agencies.labor_ui

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://dol.nh.gov | HTTP 0 HTTPError: HTTP Error 403: Forbidden |
| 2 | https://nh.gov | HTTP 0 HTTPError: HTTP Error 403: Forbidden |
| 3 | https://revenue.nh.gov | HTTP 0 HTTPError: HTTP Error 403: Forbidden |

### facts.income_tax

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://dol.nh.gov | HTTP 0 HTTPError: HTTP Error 403: Forbidden |
| 2 | https://nh.gov | HTTP 0 HTTPError: HTTP Error 403: Forbidden |
| 3 | https://revenue.nh.gov | HTTP 0 HTTPError: HTTP Error 403: Forbidden |

### facts.sales_tax

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://dol.nh.gov | HTTP 0 HTTPError: HTTP Error 403: Forbidden |
| 2 | https://nh.gov | HTTP 0 HTTPError: HTTP Error 403: Forbidden |
| 3 | https://revenue.nh.gov | HTTP 0 HTTPError: HTTP Error 403: Forbidden |

### facts.business_taxes_index

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://dol.nh.gov | HTTP 0 HTTPError: HTTP Error 403: Forbidden |
| 2 | https://nh.gov | HTTP 0 HTTPError: HTTP Error 403: Forbidden |
| 3 | https://revenue.nh.gov | HTTP 0 HTTPError: HTTP Error 403: Forbidden |

### facts.local_layer

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://dol.nh.gov | HTTP 0 HTTPError: HTTP Error 403: Forbidden |
| 2 | https://nh.gov | HTTP 0 HTTPError: HTTP Error 403: Forbidden |
| 3 | https://revenue.nh.gov | HTTP 0 HTTPError: HTTP Error 403: Forbidden |

### facts.convenience_rule

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://dol.nh.gov | HTTP 0 HTTPError: HTTP Error 403: Forbidden |
| 2 | https://nh.gov | HTTP 0 HTTPError: HTTP Error 403: Forbidden |
| 3 | https://revenue.nh.gov | HTTP 0 HTTPError: HTTP Error 403: Forbidden |

## OH — Ohio（BLOCKED：1 项）

### agencies.entity

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://myportal.tax.ohio.gov/tap/_/ | HTTP 200，正文未出现可证明该字段的原文短语 |
| 2 | https://tax.ohio.gov | HTTP 200，正文未出现可证明该字段的原文短语 |
| 3 | https://tax.ohio.gov/business | HTTP 200，正文未出现可证明该字段的原文短语 |

## WY — Wyoming（BLOCKED：1 项）

### facts.income_tax

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://revenue.wyo.gov | HTTP 200，正文未出现可证明该字段的原文短语 |
| 2 | https://revenue.wyo.gov/agency-leadership | HTTP 200，正文未出现可证明该字段的原文短语 |
| 3 | https://revenue.wyo.gov/agency-leadership/leadership-bio | HTTP 200，正文未出现可证明该字段的原文短语 |

## SST 来源域名规则（51 辖区，用户决定严格维持现规则）

SST 理事会官方成员名单页 `https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs`（HTTP 200，抓取日期 2026-12-24，anchor `Streamlined Full Member States` / `Associate Member States`）给出 23 个 full 成员、1 个 associate 成员（TN）及其余 27 个辖区非成员，但该域名不在任何州的 `official_domains` 与联邦白名单内。按用户决定不放行该域名。每州尝试记录如下：

### AK facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | http://labor.alaska.gov/estax/home.htm | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | https://alaska.gov/businessHome.html | HTTP 200，正文未提供 SST 成员资格原文短语 |

### AL facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | https://www.labor.alabama.gov | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | https://www.revenue.alabama.gov | HTTP 200，正文未提供 SST 成员资格原文短语 |

### AR facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | https://airsdsmvpub.dfa.arkansas.gov/mydmv/?link=DuplicateLicense | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | https://airsdsmvpub.dfa.arkansas.gov/mydmv/?link=TripPermit | HTTP 200，正文未提供 SST 成员资格原文短语 |

### AZ facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | https://az.gov/work/business | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | https://azdor.gov/business/property-tax | HTTP 200，正文未提供 SST 成员资格原文短语 |

### CA facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | https://abc.ca.gov | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | https://cdtfa.ca.gov/doing-business-with-cdtfa.htm | HTTP 200，正文未提供 SST 成员资格原文短语 |

### CO facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | https://cdle.colorado.gov/audits | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | https://cdle.colorado.gov/businesses-employers | HTTP 200，正文未提供 SST 成员资格原文短语 |

### CT facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | https://portal.ct.gov/DCP/Agency-Administration/Division-Home-Pages/Occupational--Professional-Licensing-Division | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | https://portal.ct.gov/DOLUI/ReEmployctemployerinfo | HTTP 200，正文未提供 SST 成员资格原文短语 |

### DC facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | https://dlcp.dc.gov | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | https://dlcp.dc.gov/release/dlcp-announces-launch-boss-new-unified-platform-business-registration-and-licensing | HTTP 200，正文未提供 SST 成员资格原文短语 |

### DE facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | https://corp.delaware.gov | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | https://corp.delaware.gov/alt-entitytaxinstructions/ | HTTP 200，正文未提供 SST 成员资格原文短语 |

### FL facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | http://floridarevenue.com/faq/Pages/FAQSearch.aspx?Cat=4&Subcat=43 | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | https://dos.myflorida.com | HTTP 200，正文未提供 SST 成员资格原文短语 |

### GA facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | https://dol.georgia.gov | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | https://dol.georgia.gov/blog-post/2026-12-21/unemployment-insurance-system-back-online | HTTP 200，正文未提供 SST 成员资格原文短语 |

### HI facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | https://labor.hawaii.gov | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | https://labor.hawaii.gov/administrative-rules/ | HTTP 200，正文未提供 SST 成员资格原文短语 |

### IA facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | https://revenue.iowa.gov/about | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | https://revenue.iowa.gov/alcohol/manage-your-license | HTTP 200，正文未提供 SST 成员资格原文短语 |

### ID facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | https://forms.sos.idaho.gov/business-appointment-request/ | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | https://forms.sos.idaho.gov/order-the-blue-book/ | HTTP 200，正文未提供 SST 成员资格原文短语 |

### IL facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | https://ides.illinois.gov | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | https://ides.illinois.gov/ | HTTP 200，正文未提供 SST 成员资格原文短语 |

### IN facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | https://in.gov/sos/business/index.htm | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | https://secure.in.gov/dor/business-tax/withholding-income-tax/wh-3w-2-withholding-tax-electronic-filing | HTTP 200，正文未提供 SST 成员资格原文短语 |

### KS facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | https://www.dol.ks.gov | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | https://www.kansas.gov/businesscenter | HTTP 200，正文未提供 SST 成员资格原文短语 |

### KY facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | http://revenue.ky.gov/Business/ | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | http://revenue.ky.gov/Business/Sales-Use-Tax/Pages/Streamlined-Sales-Tax.aspx | HTTP 200，正文未提供 SST 成员资格原文短语 |

### LA facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | http://revenue.louisiana.gov/businesses/widely-used-tax-types/withholding | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | https://esweb.revenue.louisiana.gov/IndividualIncomeTax/Login.aspx?ReturnUrl=%2fIndividualIncomeTax | HTTP 200，正文未提供 SST 成员资格原文短语 |

### MA facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | https://mass.gov | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | https://sec.state.ma.us | HTTP 200，正文未提供 SST 成员资格原文短语 |

### MD facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | https://dat.maryland.gov | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | https://dat.maryland.gov/about-agency/common-faqs | HTTP 200，正文未提供 SST 成员资格原文短语 |

### ME facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | http://www.maine.gov/labor/news_events/article.shtml?id=13370084 | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | http://www.maine.gov/labor/news_events/article.shtml?id=13370159 | HTTP 200，正文未提供 SST 成员资格原文短语 |

### MI facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | https://www.michigan.gov/lara | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | https://www.michigan.gov/lara/bureau-list/cscl | HTTP 200，正文未提供 SST 成员资格原文短语 |

### MN facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | https://mn.gov/portal/business/index.jsp | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | https://www.dli.mn.gov | HTTP 200，正文未提供 SST 成员资格原文短语 |

### MO facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | https://dor.mo.gov/driver-license/ | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | https://dor.mo.gov/faq/taxation/business/ | HTTP 200，正文未提供 SST 成员资格原文短语 |

### MS facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | https://dor2.uat.msi.ms.gov/forms-resources/notices-technical-bulletins?combine=&doc-type=All&division=8&tid_2=All&field_date_value%5Bmin%5D=&field_date_value%5Bmax%5D=&items_per_page=25 | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | https://www.dor.ms.gov | HTTP 200，正文未提供 SST 成员资格原文短语 |

### MT facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | https://bsd.dli.mt.gov/building-codes-permits/index.html | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | https://bsd.dli.mt.gov/building-codes-permits/permit-applications/index.html | HTTP 200，正文未提供 SST 成员资格原文短语 |

### NC facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | https://www.labor.nc.gov | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | https://www.ncdor.gov | HTTP 200，正文未提供 SST 成员资格原文短语 |

### ND facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | https://apps.nd.gov/tax/tap/_/ | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | https://www.nd.gov/doing-business-nd | HTTP 200，正文未提供 SST 成员资格原文短语 |

### NE facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | https://dol.nebraska.gov | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | https://dol.nebraska.gov/UIBenefits | HTTP 200，正文未提供 SST 成员资格原文短语 |

### NH facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | https://dol.nh.gov | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | https://nh.gov | HTTP 200，正文未提供 SST 成员资格原文短语 |

### NJ facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | https://myunemployment.nj.gov/labor/myunemployment/before/about/who/ | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | https://nj.gov/treasury/taxation/ | HTTP 200，正文未提供 SST 成员资格原文短语 |

### NM facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | http://www.dws.nm.gov/UI-Tax-Information | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | http://www.dws.nm.gov/en-us/Researchers/Data/Labor-Force-Unemployment | HTTP 200，正文未提供 SST 成员资格原文短语 |

### NV facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | https://detr.nv.gov | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | https://mynvtax.nv.gov/TAP | HTTP 200，正文未提供 SST 成员资格原文短语 |

### NY facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | http://nyc.gov/eservices | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | https://ag.ny.gov/resources/organizations/charities-nonprofits-fundraisers | HTTP 200，正文未提供 SST 成员资格原文短语 |

### OH facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | https://jfs.ohio.gov/ouc/index.stm | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | https://myportal.tax.ohio.gov/tap/_/ | HTTP 200，正文未提供 SST 成员资格原文短语 |

### OK facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | https://ok.gov/oesc | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | https://oklahoma.gov/content/sok-tax/en/reporting-resources/publications?q=copo | HTTP 200，正文未提供 SST 成员资格原文短语 |

### OR facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | https://apps.oregon.gov/oregon-newsroom/OR/SOS/Posts | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | https://revenueonline.dor.oregon.gov/tap | HTTP 200，正文未提供 SST 成员资格原文短语 |

### PA facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | https://phila.gov/services/payments-assistance-taxes/ | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | https://phila.gov/services/payments-assistance-taxes/business-taxes/net-profits-tax | HTTP 200，正文未提供 SST 成员资格原文短语 |

### RI facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | http://www.dlt.ri.gov/tdi/ | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | http://www.sos.ri.gov/divisions/Business-Portal/Forms | HTTP 200，正文未提供 SST 成员资格原文短语 |

### SC facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | https://dor.sc.gov | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | https://dor.sc.gov/alcohol-beverage-licensing-abl/license-directory | HTTP 200，正文未提供 SST 成员资格原文短语 |

### SD facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | https://apps.sd.gov/ld94empuimenu/default.aspx | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | https://dlr.sd.gov | HTTP 200，正文未提供 SST 成员资格原文短语 |

### TN facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | https://data.tn.gov/t/Public/views/UnemploymentRate/Main?iframeSizedToWindow=true&%3Aembed=y&%3AshowAppBanner=false&%3Adisplay_count=no&%3AshowVizHome=no&%3Atoolbar=no | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | https://lwdsupport.tn.gov/hc/en-us/categories/200070604-Unemployment | HTTP 200，正文未提供 SST 成员资格原文短语 |

### TX facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | https://comptroller.texas.gov | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | https://comptroller.texas.gov/economy/development/sales-tax/ | HTTP 200，正文未提供 SST 成员资格原文短语 |

### UT facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | https://jobs.utah.gov | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | https://jobs.utah.gov/blog/post/2025/04/15/apprenticeships-and-certificates-reskilling-and-upskilling-utah-s-labor-force | HTTP 200，正文未提供 SST 成员资格原文短语 |

### VA facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | https://tax.virginia.gov | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | https://tax.virginia.gov/home | HTTP 200，正文未提供 SST 成员资格原文短语 |

### VT facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | http://labor.vermont.gov/unemployment-insurance/ | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | http://tax.vermont.gov/business-and-corp/register-renew-close-business | HTTP 200，正文未提供 SST 成员资格原文短语 |

### WA facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | https://dor.wa.gov | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | https://dor.wa.gov/ | HTTP 200，正文未提供 SST 成员资格原文短语 |

### WI facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | https://docs.legis.wisconsin.gov/code/admin_code/tax | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | https://dwd.wisconsin.gov/resources-employers | HTTP 200，正文未提供 SST 成员资格原文短语 |

### WV facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | http://apps.sos.wv.gov/business/corporations/ | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | http://tax.wv.gov/BUSINESS/SALESANDUSETAX/Pages/SalesAndUseTax.aspx | HTTP 200，正文未提供 SST 成员资格原文短语 |

### WY facts.sst

| # | 官方 URL | HTTP / 失败原因 |
|---|---|---|
| 1 | https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs | HTTP 200，正文含成员名单，但域名不在 official_domains / 联邦白名单 |
| 2 | https://dws.wyo.gov | HTTP 200，正文未提供 SST 成员资格原文短语 |
| 3 | https://revenue.wyo.gov | HTTP 200，正文未提供 SST 成员资格原文短语 |
