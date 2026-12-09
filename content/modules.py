"""Course content: B2B Marketing from Zero to Pipeline. English and 中文.
Every idea comes from Rachel's own articles. `deeper` lists the full articles: `en` is a slug in this repo's read/ pages, `zh` is a file on the live Accelerator Consulting site. `tools` lists the hands-on activities in content/tools.py."""
import json

SITE = "https://acceleratorsconsulting.com/"

MODULES = json.loads(r'''
[
 {
  "id": "how-b2b-works",
  "minutes": 12,
  "tools": [
   "lead-journey",
   "how-b2b-works"
  ],
  "title": {
   "en": "How B2B marketing works",
   "zh": "B2B 营销是怎么运转的"
  },
  "why": {
   "en": "B2B buying isn't one person clicking a checkout button. People from several teams decide together, a salesperson closes the deal, and marketing is one of several teams in the chain. Behind those teams sit two kinds of software. Knowing which is which makes everything else in this course easier.",
   "zh": "B2B 的购买不是一个人点一下“下单”。往往是不同职能的团队一起做决定，由销售来成交，营销只是这条链上的几个团队之一。在这些团队背后，有两类软件。先分清它们，后面的内容会容易很多。"
  },
  "ideas": {
   "en": [
    "The buy decision is usually made together by people from different teams, and the sale closes through a salesperson, not a checkout button.",
    "Marketing runs campaigns and vets leads into marketing qualified leads (MQLs). The simplest MQL is the right company and the right job title. A more advanced one adds lead scoring.",
    "The marketing CRM manages the marketing side: leads, campaigns, forms, nurture emails and lead scoring. It's also called marketing automation software. Marketo, HubSpot and Pardot are the common ones.",
    "The sales CRM manages the sales side. Salesforce is the most common sales customer relationship management (CRM) system, and Microsoft Dynamics is another. The marketing CRM and the sales CRM sync leads between them.",
    "Salesforce holds the pipeline, accounts, and customer and prospect data. That makes it one of the key sources for the dashboards used in reporting.",
    "Sales development reps (SDRs) sit between marketing and sales. They qualify MQLs into sales accepted leads (SALs), through inbound follow-up and outbound prospecting.",
    "Sales works the Opportunity to close, and a lead that sales judges worth pursuing becomes a sales qualified lead (SQL). Every company defines MQL, SAL and SQL differently, so write down yours."
   ],
   "zh": [
    "买家通常是不同部门的人一起做购买决定，成交靠销售完成，而不是靠一个下单按钮。",
    "营销负责跑活动，并把线索筛成营销合格线索（Marketing Qualified Lead，MQL）。最简单的 MQL 是“对的公司 + 对的职位”，更进一步会加上线索打分（lead scoring）。",
    "营销 CRM 管理营销这一侧：线索（lead）、活动、表单、培育邮件（nurturing email）和线索打分（lead scoring）。线索打分是根据潜在买家对你们公司的兴趣，比如参加你们的活动等各方面的行为，给他加分，用分数衡量他有多感兴趣、是不是已经准备购买。它也叫营销自动化工具，常见的有 Marketo、HubSpot 和 Pardot。",
    "销售 CRM 管理销售这一侧。Salesforce 是最常见的销售客户关系管理系统（CRM），Microsoft Dynamics 也是其中之一。营销 CRM 和销售 CRM 之间会同步线索。",
    "Salesforce 里存放着销售管道、客户账户（account），以及客户和潜在客户的数据，所以它是支撑报表看板的关键数据来源之一。",
    "销售开发代表（Sales Development Rep，SDR）夹在营销和销售之间，把 MQL 筛成销售接受线索（Sales Accepted Lead，SAL），既跟进入站线索，也主动做外呼。",
    "销售负责推进 Opportunity 直到成交，销售认为值得跟进的线索就是销售合格线索（Sales Qualified Lead，SQL）。每家公司对 MQL、SAL、SQL 的定义都不一样，所以要写下你们自己的。"
   ]
  },
  "real": {
   "en": "Typically in Salesforce, Leads and Contacts are separate tabs. Usually you want to upload new people as Leads first, then have the SDR or sales team convert them into Contacts, so they're tracked properly.",
   "zh": "在 Salesforce 里，Lead 和 Contact 通常是两个不同的标签页。一般的做法是：先把新的人以 Lead 的身份上传，再由 SDR 或销售团队把他们转化成 Contact，这样才能被正确追踪。"
  },
  "todo": {
   "en": [
    "Write down your company's definition of MQL, SAL and SQL.",
    "Find out which marketing CRM and which sales CRM your company uses.",
    "Find out who owns the sync between them.",
    "Find out who converts a qualified Lead into a Contact.",
    "Find out where the pipeline dashboards get their data."
   ],
   "zh": [
    "写下你们公司对 MQL、SAL、SQL 的定义。",
    "弄清楚你们公司用的是哪个营销 CRM、哪个销售 CRM。",
    "弄清楚谁负责两者之间的同步。",
    "弄清楚线索合格之后，谁负责把 Lead 转化成 Contact。",
    "弄清楚销售管道的看板，数据是从哪里来的。"
   ]
  },
  "quiz": [
   {
    "q": {
     "en": "Marketo, HubSpot and Pardot are examples of which kind of software?",
     "zh": "Marketo、HubSpot 和 Pardot 属于哪一类软件？"
    },
    "o": {
     "en": [
      "Marketing CRM (marketing automation)",
      "Sales CRMs",
      "Ad platforms"
     ],
     "zh": [
      "营销 CRM（营销自动化）",
      "销售 CRM",
      "广告平台"
     ]
    },
    "a": 0,
    "e": {
     "en": "They manage leads, campaigns, forms, nurture emails and lead scoring. Salesforce is the sales CRM they sync with.",
     "zh": "它们管理线索（lead）、活动、表单、培育邮件（nurturing email）和线索打分（lead scoring）。它们同步的对象是销售 CRM，比如 Salesforce。"
    }
   },
   {
    "q": {
     "en": "How should a new prospect usually enter Salesforce?",
     "zh": "新的潜在客户通常应该怎样进入 Salesforce？"
    },
    "o": {
     "en": [
      "As a Lead first, then converted to a Contact",
      "Straight in as a Contact",
      "As an Opportunity"
     ],
     "zh": [
      "先以 Lead 进入，再转化成 Contact",
      "直接作为 Contact",
      "作为 Opportunity"
     ]
    },
    "a": 0,
    "e": {
     "en": "Leads keep the source and campaign. The SDR or sales team converts them into Contacts so tracking stays intact.",
     "zh": "Lead 会保留来源和所属活动。由 SDR 或销售团队把它转化成 Contact，追踪才不会断。"
    }
   },
   {
    "q": {
     "en": "What should you do first at a new B2B company?",
     "zh": "到一家新的 B2B 公司，第一件事应该做什么？"
    },
    "o": {
     "en": [
      "Launch a campaign",
      "Get the MQL and SQL definitions straight",
      "Buy a new tool"
     ],
     "zh": [
      "马上开一个活动",
      "弄清楚 MQL 和 SQL 的定义",
      "买一个新工具"
     ]
    },
    "a": 1,
    "e": {
     "en": "Every company defines them differently, and everything else builds on those two definitions.",
     "zh": "每家公司的定义都不一样，后面所有的事都建立在这两个定义上。"
    }
   }
  ],
  "deeper": [
   {
    "en": "b2b-team-roles-salesforce-pipeline",
    "zh": "b2b-team-roles-salesforce-pipeline.html",
    "t_zh": "B2B Marketing的上下游"
   },
   {
    "zh": "zh-31.html",
    "t_zh": "B2B市场营销工作科普"
   }
  ]
 },
 {
  "id": "teams-and-roles",
  "minutes": 15,
  "tools": [
   "gtm-line",
   "teams-map",
   "teams-match"
  ],
  "title": {
   "en": "The teams and how they work together",
   "zh": "团队分工与协作"
  },
  "why": {
   "en": "On paper the B2B marketing org chart looks simple. In practice it's a set of teams and handoffs. Knowing what each team owns, and where it hands off to the next, explains why data breaks and why teams disagree.",
   "zh": "B2B 营销的组织架构，纸面上看很简单，实际上是一组团队和一连串的交接。弄清楚每个团队负责什么、在哪里交接，你就能明白数据为什么会出问题、团队之间为什么会有分歧。"
  },
  "ideas": {
   "en": [
    "Product management tells the company what's being built, which features ship and what the priorities are. It hands that to product marketing.",
    "Product marketing (PMM) turns product updates into go-to-market strategy: audience research, competitive analysis, positioning and messaging. They talk to sales and customer success, and they're the front end of the marketing machine.",
    "Demand generation, also called growth marketing, brings in leads through campaigns across paid and organic channels. It works closely with sales, SDRs, agencies and outside vendors to generate pipeline.",
    "Paid media owners run channels like paid search and paid social. After budgets are set, they take the brief and decide the strategy, keywords and bidding for their channel.",
    "Marketing operations makes the infrastructure work: CRM integrations, lead scoring in Marketo or HubSpot, automation workflows and the reporting dashboards.",
    "Content marketing and corporate communications produce blog posts, whitepapers, press releases, webinars and social content, and often own the editorial calendar. Public relations builds relationships with the trade press.",
    "Field marketing, also called event marketing, works directly with sales to generate leads in specific regions or industries, through events and conferences.",
    "Marketing analytics measures campaign performance, attributes revenue to marketing and builds the reporting.",
    "SDRs qualify leads for sales. Sales runs the demo and closes. Sales operations keeps Salesforce, the pipeline stages and the reports in order.",
    "From idea to results, the work runs as a line: go-to-market strategy, campaign planning, content, paid execution, measurement and optimization. Paid media sits in the middle to late part of that line."
   ],
   "zh": [
    "产品管理告诉公司在做什么产品、哪些功能上线、优先级是什么，并把这些交给产品营销。",
    "产品营销（PMM）把产品更新变成 go-to-market 策略：受众研究、竞品分析、定位和信息。他们会和销售、客户成功沟通，是整台营销机器的前端。",
    "需求生成（Demand Generation），也叫增长营销（Growth Marketing），通过付费和自然渠道的活动带来线索。它要和销售、SDR、agency 以及外部供应商紧密合作，才能真正产生销售管道。",
    "付费媒体负责人运营付费搜索、付费社媒等渠道。预算定下来之后，他们拿到 brief，再决定自己渠道的策略、关键词和出价。",
    "营销运营让整套基础设施跑起来：CRM 集成、在 Marketo 或 HubSpot 里设置线索打分（lead scoring）、搭建自动化流程，以及维护报表看板。",
    "内容营销和企业传播负责博客、白皮书、新闻稿、网络研讨会和社媒内容，通常也负责内容日历。公关（PR）负责维护和行业媒体的关系。",
    "现场营销（Field Marketing），有的公司叫活动营销（Event Marketing），直接和销售配合，通过活动和会议，在特定地区或行业里获取线索。",
    "营销数据分析负责衡量活动表现、把收入归因到营销活动，并搭建报表。",
    "SDR 为销售筛选线索，销售负责做演示和成交，销售运营（Sales Ops）负责让 Salesforce、销售管道阶段和报表保持有序。",
    "从想法到结果，工作像一条流水线：go-to-market 策略、活动规划、内容、付费执行、衡量和优化。付费媒体处在这条线的中后段。"
   ]
  },
  "real": {
   "en": "The companies where I've seen B2B marketing work best are the ones where sales and marketing collaborate closely to track pipeline progression together, where the CRM data is clean and trusted, and where leadership treats marketing as a revenue function, not a cost center.",
   "zh": "我见过 B2B 营销做得最好的公司，都有这几个共同点：销售和营销紧密合作，一起追踪管道的推进，CRM 数据干净、可信，领导层把营销当作创造收入的部门，而不是成本中心。"
  },
  "todo": {
   "en": [
    "List which of these teams exist at your company, and which ones are missing.",
    "Write one sentence on what each team owns.",
    "Write down who hands off to whom, from campaign to closed deal.",
    "Find the spot where two teams disagree most, and write down why."
   ],
   "zh": [
    "列出你们公司有这些团队中的哪些，缺了哪些。",
    "给每个团队写一句话：它负责什么。",
    "写下从活动到成交，是谁交接给谁。",
    "找出两个团队分歧最大的地方，并写下原因。"
   ]
  },
  "quiz": [
   {
    "q": {
     "en": "Which team turns product updates into go-to-market strategy?",
     "zh": "哪个团队把产品更新变成 go-to-market 策略？"
    },
    "o": {
     "en": [
      "Product marketing",
      "Sales operations",
      "Field marketing"
     ],
     "zh": [
      "产品营销",
      "销售运营",
      "现场营销"
     ]
    },
    "a": 0,
    "e": {
     "en": "Product marketing does the audience research, competitive analysis, positioning and messaging.",
     "zh": "产品营销负责受众研究、竞品分析、定位和信息。"
    }
   },
   {
    "q": {
     "en": "Who sets up lead scoring and keeps the reporting dashboards running?",
     "zh": "谁负责搭建线索打分（lead scoring），并让报表看板持续运转？"
    },
    "o": {
     "en": [
      "Marketing operations",
      "Public relations",
      "Paid media"
     ],
     "zh": [
      "营销运营",
      "公关",
      "付费媒体"
     ]
    },
    "a": 0,
    "e": {
     "en": "Without strong marketing ops, demand gen is flying blind.",
     "zh": "没有强大的营销运营，需求生成就像是闭着眼睛在飞。"
    }
   },
   {
    "q": {
     "en": "Which team works directly with sales at events and conferences in specific regions?",
     "zh": "哪个团队在特定地区的活动和会议上，直接和销售配合？"
    },
    "o": {
     "en": [
      "Field (event) marketing",
      "Marketing analytics",
      "Content marketing"
     ],
     "zh": [
      "现场（活动）营销",
      "营销数据分析",
      "内容营销"
     ]
    },
    "a": 0,
    "e": {
     "en": "In B2B, field marketing is often where the highest-quality leads come from, because decision makers buy on relationships.",
     "zh": "在 B2B 里，现场营销往往是最高质量线索的来源，因为决策者靠关系做购买决定。"
    }
   }
  ],
  "deeper": [
   {
    "en": "b2b-marketing-roles-teams-guide",
    "zh": "zh-28.html",
    "t_zh": "B2B的重要营销渠道和团队"
   },
   {
    "en": "ai-execution-vs-marketing-strategy",
    "zh": "ai-execution-vs-marketing-strategy-zh.html",
    "t_zh": "用AI写广告文案很快，但AI替代不了strategy"
   },
   {
    "zh": "zh-42.html",
    "t_zh": "B2B互联网公司热门营销职位"
   },
   {
    "zh": "zh-54.html",
    "t_zh": "美国营销热门工作：增长营销经理Demand Gen"
   },
   {
    "zh": "zh-53.html",
    "t_zh": "美国营销热门工作：产品营销经理PMM"
   },
   {
    "zh": "zh-71.html",
    "t_zh": "市场营销热门工作：营销运营经理"
   }
  ]
 },
 {
  "id": "pick-the-channels",
  "minutes": 18,
  "title": {
   "en": "Pick the channels",
   "zh": "选择渠道"
  },
  "why": {
   "en": "B2B channels work differently from B2C ones, so a consumer playbook won't carry over. Each channel can target in a different way and suits a different funnel stage. Retargeting is what ties them together.",
   "zh": "B2B 的渠道和 B2C 不一样，不能直接套消费品的打法。每个渠道的定向方式不同，适合的漏斗阶段也不同，而 retargeting 是把它们串起来的关键。"
  },
  "ideas": {
   "en": [
    "The usual B2B paid mix: LinkedIn Ads, Google Ads, programmatic display through ZoomInfo, content syndication, publisher e-blasts and association webinars.",
    "LinkedIn targets by job title, company, industry and size. Google targets by keywords and search intent. ZoomInfo display targets at the account level.",
    "Map channels to the funnel: LinkedIn fits the top and middle, Google the middle and bottom, association webinars the top to middle.",
    "You measure ABM by penetration of the account list: how many target companies engaged, met with sales or became an active opportunity. It only works when CRM data is clean and sales and marketing coordinate their outreach.",
    "Email is a powerful nurture engine, not a broadcast tool. Most buyers don't convert the first time they meet you, so you attract them first and then move them into email nurture sequences.",
    "Events are often the biggest budget line. Build the tracking before the booth goes up, so you can prove what they produced.",
    "Name every link with UTM tracking tags the same way across the team, or the results won't roll up."
   ],
   "zh": [
    "常见的 B2B 付费组合：LinkedIn Ads、Google Ads、通过 ZoomInfo 做的 programmatic display、content syndication、行业媒体的 e-blast 和行业协会联合的 webinar。",
    "LinkedIn 可以按职位、公司、行业和规模定向；Google 按关键词和搜索意图；ZoomInfo display 是按目标账户（account）定向。",
    "把渠道对应到漏斗：LinkedIn 适合顶部和中部，Google 适合中部和底部，行业协会 webinar 适合顶部到中部。",
    "衡量 ABM 看的是账户名单的渗透程度：有多少目标公司互动过、和销售见过面，或者变成了真实的商机。前提是 CRM 数据干净，销售和营销的触达要彼此配合。",
    "邮件是很强的培育引擎，不是群发工具。大多数买家第一次接触你时不会转化，所以通常先把他们吸引进来，再放进邮件培育序列（nurture sequence）里。",
    "活动往往是预算最大的一块。在展位搭起来之前就要建好追踪，才能证明它带来了什么。",
    "每个链接都要用统一的方式打 UTM 追踪参数，否则结果没办法汇总。"
   ]
  },
  "real": {
   "en": "At many companies events take 50%, 60% or even 70% of the marketing budget, because in-person is the best way to reach the people who can actually sign. Digital rarely reaches the most senior decision makers. That's exactly why events need tracking from day one.",
   "zh": "很多公司里，活动预算占整个营销预算的 50%、60%，甚至 70%，因为想接触到真正能拍板的人，线下是最有效的方式。digital 很难触达职位最高的决策者。正因为这样，活动从第一天起就要有追踪。"
  },
  "todo": {
   "en": [
    "Map each channel you use to a funnel stage.",
    "Write one naming standard for your UTM tracking tags and share it with the team.",
    "For your next event, decide how you'll capture leads and sort them hot, warm or cold.",
    "Set up retargeting pools: video viewers, ad clickers, site visitors and your lead lists."
   ],
   "zh": [
    "把你用到的每个渠道对应到一个漏斗阶段。",
    "给 UTM 追踪参数写一份统一的命名规范，并发给团队。",
    "下一场活动之前，想好怎么抓取线索，并按热、温、冷分类。",
    "建好 retargeting 人群池：看过视频的人、点过广告的人、访问过网站的人，以及已有的线索名单。"
   ]
  },
  "quiz": [
   {
    "q": {
     "en": "Which channel can target by job title, company and industry?",
     "zh": "哪个渠道可以按职位、公司和行业定向？"
    },
    "o": {
     "en": [
      "LinkedIn Ads",
      "Google Search Ads",
      "A WordPress plugin"
     ],
     "zh": [
      "LinkedIn Ads",
      "Google 搜索广告",
      "一个 WordPress 插件"
     ]
    },
    "a": 0,
    "e": {
     "en": "Google works on keywords and intent, so you can't say \"only show this to CFOs.\"",
     "zh": "Google 是按关键词和搜索意图，你没办法说“只给 CFO 看”。"
    }
   },
   {
    "q": {
     "en": "What is the idea behind ABM?",
     "zh": "ABM 的核心思路是什么？"
    },
    "o": {
     "en": [
      "Start from a list of target companies and market to the right people inside them",
      "Run broad campaigns and see who shows up",
      "Only email existing customers"
     ],
     "zh": [
      "从目标公司名单出发，营销给这些公司里对的人",
      "先跑宽泛的活动，再看谁来了",
      "只给现有客户发邮件"
     ]
    },
    "a": 0,
    "e": {
     "en": "ABM starts with the Target Account List, and you measure how many of those companies engage, not how many leads you get.",
     "zh": "ABM 从目标账户名单开始，衡量的是有多少目标公司互动了，而不是线索数量。"
    }
   },
   {
    "q": {
     "en": "What ties your channels together?",
     "zh": "什么把各个渠道串起来？"
    },
    "o": {
     "en": [
      "Retargeting",
      "A bigger budget",
      "More landing pages"
     ],
     "zh": [
      "Retargeting",
      "更大的预算",
      "更多落地页"
     ]
    },
    "a": 0,
    "e": {
     "en": "Retargeting lets one channel hand people to the next, for example LinkedIn first, then Google when they start searching.",
     "zh": "retargeting 让一个渠道把人交接给下一个渠道，比如先 LinkedIn，等对方开始搜索时再由 Google 接住。"
    }
   }
  ],
  "deeper": [
   {
    "en": "account-based-marketing-abm-strategy-guide",
    "zh": "zh-33.html",
    "t_zh": "B2B营销：如何善用ABM策略"
   },
   {
    "en": "b2b-paid-media-planning",
    "zh": "b2b-paid-media-planning-zh.html",
    "t_zh": "做B2B Campaign，付费渠道怎么选、内容怎么配"
   },
   {
    "en": "linkedin-ads-b2b-basics",
    "zh": "zh-55.html",
    "t_zh": "B2B营销：免费拿到LinkedIn Ads证"
   },
   {
    "en": "email-marketing-b2b-guide",
    "zh": "zh-34.html",
    "t_zh": "美国市场营销渠道之Email Marketing"
   },
   {
    "en": "b2b-event-marketing-guide",
    "zh": "zh-32.html",
    "t_zh": "B2B之Event Marketing介绍"
   },
   {
    "en": "content-marketing-funnel",
    "zh": "zh-62.html",
    "t_zh": "市场营销内容变现策略"
   },
   {
    "en": "b2b-content-marketing-roi",
    "zh": "zh-57.html",
    "t_zh": "美国内容营销推广与ROI"
   },
   {
    "en": "seo-tools-and-learning-resources",
    "zh": "zh-67.html",
    "t_zh": "学习SEO的重要工具"
   },
   {
    "en": "b2b-event-marketing-tracking",
    "zh": "b2b-event-marketing-tracking-zh.html",
    "t_zh": "B2B Event Marketing：如何建一套真正能衡量贡献的系统"
   }
  ],
  "tools": [
   "funnel",
   "pick-the-channels"
  ]
 },
 {
  "id": "content-strategy",
  "minutes": 15,
  "tools": [
   "stages",
   "content-match"
  ],
  "title": {
   "en": "Content strategy by funnel stage",
   "zh": "按漏斗阶段做内容策略"
  },
  "why": {
   "en": "Content is what moves a buyer from stranger to ready to talk to sales. But one piece of content can't do every job. A blog post that builds awareness won't close a deal, and a case study is wasted on someone who has never heard of you. So you plan content by funnel stage: top, middle and bottom.",
   "zh": "内容是把买家从陌生人推到愿意和销售谈的那股力量。但一篇内容做不了所有的事：能建立认知的博客文章成交不了单，而一份案例研究给一个从没听过你的人看也是浪费。所以要按漏斗阶段来规划内容：顶部、中部和底部。"
  },
  "ideas": {
   "en": [
    "The funnel has three stages. Top of funnel is TOFU, middle is MOFU and bottom is BOFU. Each stage matches what the buyer is thinking at that moment.",
    "TOFU is awareness. The buyer has a problem but isn't looking for a vendor yet. Content here teaches and attracts: blog posts, social posts, short videos, podcasts, industry reports, infographics and thought leadership webinars. Keep it open, with no form, so people can find it.",
    "MOFU is consideration. The buyer is researching and comparing, so you need to earn trust and show you understand the problem. Content here goes deeper: whitepapers, how-to guides, eBooks, checklists and templates, webinars, comparison guides, analyst reports and email nurture series. This is where you usually ask for an email address.",
    "BOFU is decision. The buyer is close to choosing, so the content proves you can deliver: case studies, customer stories, product demos, free trials, ROI calculators, pricing pages, product comparisons and testimonials. The call to action is a demo or a conversation with sales.",
    "Each stage has a different job, so measure it differently. TOFU: traffic, reach and new subscribers. MOFU: downloads, leads and email engagement. BOFU: demo requests, opportunities and win rate.",
    "Reuse one big piece across stages. A single research report can become blog posts, social clips, a webinar and a nurture email series, so you don't start from zero every time.",
    "Content doesn't stop at the sale. Customers also need onboarding guides, tips and success stories, which help with renewals and give you proof for the next buyer."
   ],
   "zh": [
    "漏斗有三个阶段：顶部叫 TOFU（top of funnel），中部叫 MOFU（middle of funnel），底部叫 BOFU（bottom of funnel）。每个阶段对应买家当时心里在想什么。",
    "TOFU 是建立认知。买家有问题，但还没开始找供应商。这里的内容负责教育和吸引：博客文章、社交媒体帖子、短视频、播客、行业报告、信息图和思想领导力 webinar。保持开放，不要设表单，让人容易找到。",
    "MOFU 是考虑阶段。买家在研究和比较，你需要赢得信任，并表明你懂这个问题。这里的内容更深：白皮书、操作指南、电子书、清单和模板、webinar、对比指南、分析师报告和邮件培育序列。这里通常会让对方留下邮箱。",
    "BOFU 是决策阶段。买家快要做选择了，所以内容要证明你能做到：案例研究、客户故事、产品演示、免费试用、ROI 计算器、价格页、产品对比和客户评价。行动号召是预约演示或和销售聊一聊。",
    "每个阶段的任务不同，衡量方式也不同。TOFU：流量、触达和新订阅者。MOFU：下载量、线索和邮件互动。BOFU：演示申请、商机和赢单率。",
    "一份大内容可以在不同阶段反复使用。一份调研报告可以拆成博客文章、社交短内容、一场 webinar 和一组培育邮件，不用每次从零开始。",
    "内容不会在成交时结束。客户也需要上手指南、使用技巧和成功案例，这些能帮助续约，也给下一位买家提供证明。"
   ]
  },
  "real": {
   "en": "Most B2B content libraries are heavy at the top, with lots of blog posts, and thin at the bottom. Sales keeps asking marketing for case studies and nobody has them. Before you create anything new, label what you already have by stage and see where the gap is.",
   "zh": "多数 B2B 公司的内容库顶部很重，博客文章一大堆，底部却很薄。销售总在向营销要案例研究，却没人有。在做新内容之前，先把现有的内容按阶段标一遍，看看缺口在哪里。"
  },
  "todo": {
   "en": [
    "List your ten best pieces of content and label each one TOFU, MOFU or BOFU.",
    "Find the stage with the fewest pieces. That's your next content project.",
    "Pick one big asset and write down four smaller pieces it could become.",
    "Decide which assets sit behind a form and which stay open, and why."
   ],
   "zh": [
    "列出你最好的十份内容，给每一份标上 TOFU、MOFU 或 BOFU。",
    "找出内容最少的那个阶段，那就是你下一个内容项目。",
    "挑一份大内容，写下它可以拆成的四份小内容。",
    "决定哪些内容放在表单后面、哪些保持开放，并想清楚为什么。"
   ]
  },
  "quiz": [
   {
    "q": {
     "en": "A buyer knows they have a problem but isn't looking for a vendor yet. Which stage is that?",
     "zh": "买家知道自己有问题，但还没开始找供应商，这是哪个阶段？"
    },
    "o": {
     "en": [
      "TOFU",
      "MOFU",
      "BOFU"
     ],
     "zh": [
      "TOFU",
      "MOFU",
      "BOFU"
     ]
    },
    "a": 0,
    "e": {
     "en": "At the top of the funnel the job is awareness, so you teach and attract rather than sell.",
     "zh": "漏斗顶部的任务是建立认知，所以重点是教育和吸引，而不是推销。"
    }
   },
   {
    "q": {
     "en": "Which content fits the bottom of the funnel best?",
     "zh": "哪种内容最适合漏斗底部？"
    },
    "o": {
     "en": [
      "A trend blog post",
      "A customer case study",
      "A podcast episode"
     ],
     "zh": [
      "一篇趋势博客",
      "一份客户案例研究",
      "一期播客"
     ]
    },
    "a": 1,
    "e": {
     "en": "Case studies prove you can deliver, which is what a buyer close to deciding needs.",
     "zh": "案例研究证明你能做到，这正是快要做决定的买家需要的。"
    }
   },
   {
    "q": {
     "en": "Where do you usually ask for an email address?",
     "zh": "通常在哪个阶段让对方留下邮箱？"
    },
    "o": {
     "en": [
      "TOFU content",
      "MOFU content",
      "Everywhere"
     ],
     "zh": [
      "TOFU 内容",
      "MOFU 内容",
      "所有地方"
     ]
    },
    "a": 1,
    "e": {
     "en": "Mid-funnel assets such as guides and whitepapers are worth an email address. Top-of-funnel content stays open so people can find it.",
     "zh": "指南、白皮书这类中部内容值得对方留下邮箱。顶部内容保持开放，方便被人找到。"
    }
   }
  ],
  "deeper": [
   {
    "en": "content-marketing-funnel",
    "zh": "zh-62.html",
    "t_zh": "市场营销内容变现策略"
   },
   {
    "en": "b2b-content-marketing-roi",
    "zh": "zh-57.html",
    "t_zh": "美国内容营销推广与ROI"
   },
   {
    "en": "email-marketing-b2b-guide",
    "zh": "zh-34.html",
    "t_zh": "美国市场营销渠道之Email Marketing"
   }
  ]
 },
 {
  "id": "account-based-marketing",
  "minutes": 15,
  "tools": [
   "abm-vs-leadgen",
   "abm-steps",
   "abm-tools"
  ],
  "title": {
   "en": "Account-based marketing (ABM)",
   "zh": "账户营销（ABM）"
  },
  "why": {
   "en": "Traditional lead generation casts a wide net and sees who shows up. That works when you sell to many buyers at a lower price. When each deal is large and only a few hundred companies could ever buy, a wide net wastes money. Account-based marketing (ABM) flips the order: pick the companies first, then market to the people inside them.",
   "zh": "传统的线索获取（lead generation）是撒大网，看谁来。当你面向很多买家、单价不高时，这样可行。但如果每笔单子很大，而且可能买你产品的公司只有几百家，撒大网就是浪费。账户营销（ABM）把顺序反过来：先选定公司，再对这些公司里的人做营销。"
  },
  "ideas": {
   "en": [
    "What is ABM? You start with a list of specific companies you want to win, called the Target Account List (TAL), and build your marketing around reaching the right people inside them.",
    "Why it's different from lead generation: lead generation counts leads and cost per lead. ABM counts accounts, and asks how many target companies engaged and how many became real opportunities. Use the comparison below.",
    "ABM comes in three sizes. One-to-one means a custom plan for a handful of strategic accounts. One-to-few groups similar accounts, for example by industry. One-to-many uses the same programs for a larger list, with some personalization.",
    "The Target Account List is the foundation. Sales and marketing build it together from companies that fit your ideal customer profile (ICP), prioritized by size, industry, intent signals, existing relationships or strategic importance. Keep it in Salesforce from the start so every interaction can be tracked.",
    "Typical channels: paid ads aimed at the list (LinkedIn account targeting, Google Ads customer match, retargeting on Meta and display), SDR outreach, direct mail and gifting, events such as executive dinners, and personalized landing pages and emails.",
    "Typical tools: ZoomInfo or Clay for company and contact data, intent data platforms such as 6sense, Demandbase, Terminus and Bombora to see who is researching your category, the ad platforms above, and Salesforce to track it all.",
    "Measure ABM by penetration of the account list: how many target companies engaged, met with sales or became an active opportunity, and how fast those deals move and how often they close. It only works when CRM data is clean and sales and marketing coordinate their outreach."
   ],
   "zh": [
    "什么是 ABM？先列出你想拿下的具体公司，这份名单叫目标账户名单（Target Account List，TAL），然后围绕触达这些公司里的对的人来设计营销。",
    "它和线索获取的不同：线索获取数的是线索数量和每条线索的成本。ABM 数的是账户，看有多少目标公司互动过、有多少变成了真实商机。看下面的对比。",
    "ABM 有三种规模。一对一是为少数战略账户定制方案；一对几是把相似的账户分组，比如按行业；一对多是对一份更大的名单用同一套活动，只做一些个性化。",
    "目标账户名单是基础。销售和营销一起，从符合理想客户画像（Ideal Customer Profile，ICP）的公司里建立名单，并按规模、行业、意向信号、已有关系或战略重要性排序。从一开始就放进 Salesforce，这样每一次互动都能追踪。",
    "常见渠道：针对名单投放的付费广告（LinkedIn 账户定向、Google Ads 客户匹配、Meta 和展示广告的 retargeting）、SDR 触达、直邮和礼品、高管晚宴这类活动，以及个性化的落地页和邮件。",
    "常见工具：用 ZoomInfo 或 Clay 获取公司和联系人数据；用 6sense、Demandbase、Terminus、Bombora 这类意向数据平台看谁在研究你的品类；用上面提到的广告平台；再用 Salesforce 把一切追踪起来。",
    "用账户名单的渗透程度来衡量 ABM：有多少目标公司互动过、和销售见过面或变成了真实商机，这些单子推进得多快、成交率多高。它只有在 CRM 数据干净、销售和营销协调触达时才会有效。"
   ]
  },
  "real": {
   "en": "Most ABM programs fail because marketing builds the account list alone. If sales doesn't agree on the list, they won't follow up on it. Start small with 20 to 50 accounts, agree on the list together, and expand once it works.",
   "zh": "多数 ABM 项目失败，是因为营销自己建了名单。销售不认可这份名单，就不会去跟进。从 20 到 50 个账户开始，一起确定名单，做出效果再扩大。"
  },
  "todo": {
   "en": [
    "Pick 20 target accounts with sales and put them in Salesforce.",
    "For each account, write down who is in the buying group: the roles that decide, influence and use the product.",
    "Choose two channels to start, for example LinkedIn ads and SDR outreach, and plan how they line up.",
    "Decide how you'll measure success: accounts engaged, meetings and pipeline from the list, not leads."
   ],
   "zh": [
    "和销售一起选出 20 个目标账户，放进 Salesforce。",
    "为每个账户写下买家小组里有谁：谁拍板、谁影响、谁使用。",
    "先选两个渠道，比如 LinkedIn 广告和 SDR 触达，并规划它们怎么配合。",
    "决定怎么衡量成功：互动的账户数、来自名单的会议和销售管道，而不是线索数。"
   ]
  },
  "quiz": [
   {
    "q": {
     "en": "What does ABM start with?",
     "zh": "ABM 从什么开始？"
    },
    "o": {
     "en": [
      "A broad ad campaign",
      "A list of specific target companies",
      "A free eBook"
     ],
     "zh": [
      "一场大范围的广告活动",
      "一份具体的目标公司名单",
      "一本免费电子书"
     ]
    },
    "a": 1,
    "e": {
     "en": "ABM picks the companies first, then markets to the people inside them.",
     "zh": "ABM 先选公司，再对这些公司里的人做营销。"
    }
   },
   {
    "q": {
     "en": "Which metric fits ABM best?",
     "zh": "哪个指标最适合 ABM？"
    },
    "o": {
     "en": [
      "Cost per lead",
      "Number of target accounts that engaged",
      "Total website visits"
     ],
     "zh": [
      "每条线索成本",
      "互动过的目标账户数量",
      "网站总访问量"
     ]
    },
    "a": 1,
    "e": {
     "en": "ABM counts accounts, not leads, because the goal is to win a specific list of companies.",
     "zh": "ABM 数的是账户而不是线索，因为目标是拿下一份具体的公司名单。"
    }
   },
   {
    "q": {
     "en": "Why do many ABM programs fail?",
     "zh": "很多 ABM 项目为什么失败？"
    },
    "o": {
     "en": [
      "Marketing builds the list without sales",
      "The ads cost too much",
      "There is no email"
     ],
     "zh": [
      "营销没有和销售一起建名单",
      "广告太贵",
      "没有邮件"
     ]
    },
    "a": 0,
    "e": {
     "en": "If sales doesn't agree on the account list, they won't follow up on it.",
     "zh": "销售不认可名单，就不会去跟进。"
    }
   }
  ],
  "deeper": [
   {
    "en": "account-based-marketing-abm-strategy-guide",
    "zh": "zh-33.html",
    "t_zh": "B2B营销：如何善用ABM策略"
   },
   {
    "en": "b2b-paid-media-planning",
    "zh": "b2b-paid-media-planning-zh.html",
    "t_zh": "做B2B Campaign，付费渠道怎么选、内容怎么配"
   }
  ]
 },
 {
  "id": "tools-and-automation",
  "minutes": 10,
  "title": {
   "en": "Tools and automation",
   "zh": "工具与自动化"
  },
  "why": {
   "en": "You don't need to be certified in every tool. You do need to know what each category does and have real depth in one or two. The tools are infrastructure that makes a good strategy executable. They aren't the skill itself.",
   "zh": "你不需要每个工具都考证，但要知道每一类工具是做什么的，并且至少有一两个用得很深。工具是让好策略能落地的基础设施，它本身不是技能。"
  },
  "ideas": {
   "en": [
    "Marketing automation: HubSpot, Marketo and Pardot. HubSpot is the most accessible, with useful free certification.",
    "Lead scoring example: registering for an event is 20 points, attending adds 40, viewing more content adds 20. At about 100 points the lead is interested enough for sales.",
    "Don't hand a lead to sales after one webinar. Automation fills that gap and passes them over when the score says they're ready.",
    "Salesforce is the sales CRM you need to know, and Microsoft Dynamics is another. ZoomInfo and Outreach support prospecting and sales outreach.",
    "Google Analytics is the baseline. Looker, Tableau and Domo build cross-channel dashboards.",
    "AI tools help with the grunt work: AI-built creative, brand monitoring, outbound email drafts, website chatbots that act like a 24/7 sales development rep (SDR), and lead scoring in Salesforce Einstein. They don't replace marketers."
   ],
   "zh": [
    "营销自动化：HubSpot、Marketo、Pardot。HubSpot 上手最容易，免费认证也很实用。",
    "线索打分（lead scoring）的例子：报名活动 20 分，真的到场再加 40 分，参加后又去看其他内容再加 20 分。累积到大约 100 分，就说明这条线索对公司有足够兴趣，可以交给销售。",
    "不要因为对方只看了一场网络研讨会就马上让销售去联系。自动化正是用来补这个缺口，等打分显示对方准备好了再交接。",
    "Salesforce 是必须会的销售 CRM，Microsoft Dynamics 也是其中之一。ZoomInfo 和 Outreach 用于找潜在客户和销售外呼。",
    "Google Analytics 是基础。Looker、Tableau、Domo 用来搭跨渠道的看板。",
    "AI 工具擅长处理琐碎的活：AI 生成素材、品牌监测、外呼邮件草稿、像 24 小时在线的销售开发代表（Sales Development Rep，SDR）一样的网站聊天机器人，以及 Salesforce Einstein 的线索打分（lead scoring）。它们不会取代营销人。"
   ]
  },
  "real": {
   "en": "If someone only attended one online talk and a salesperson calls to say \"I saw you attended our talk, want to speak with us?\", that's awkward. If they say they haven't decided to buy anything yet, the conversation is over. Lead scoring exists to stop that.",
   "zh": "如果一个人只看了一场线上讲座，销售就打电话说“我看到你参加了我们的讲座，要不要聊聊？”，这会很尴尬。如果对方说还没打算买，这条线索就凉了。线索打分（lead scoring）就是为了避免这种情况。"
  },
  "todo": {
   "en": [
    "List your tool stack by category: ads, automation, CRM, analytics, events.",
    "Pick one platform to learn deeply. HubSpot is the easiest start.",
    "Write a simple scoring model: actions and points.",
    "Decide the score that hands a lead to sales.",
    "Choose one task AI can take off your plate this month."
   ],
   "zh": [
    "按类别列出你的工具栈：广告、自动化、CRM、分析、活动。",
    "选一个平台深入学，HubSpot 是最容易的起点。",
    "写一个简单的打分模型：什么行为给多少分。",
    "决定达到多少分就交给销售。",
    "选一件这个月可以交给 AI 的事。"
   ]
  },
  "quiz": [
   {
    "q": {
     "en": "Which is the most accessible marketing automation platform to start with?",
     "zh": "哪个营销自动化平台最适合入门？"
    },
    "o": {
     "en": [
      "HubSpot",
      "A spreadsheet",
      "An ABM platform"
     ],
     "zh": [
      "HubSpot",
      "一张电子表格",
      "ABM 平台"
     ]
    },
    "a": 0,
    "e": {
     "en": "It has a clean interface, a reasonable learning curve and free certification courses.",
     "zh": "界面清爽、学习曲线合理，还有免费的认证课程。"
    }
   },
   {
    "q": {
     "en": "Why use lead scoring?",
     "zh": "为什么要用线索打分（lead scoring）？"
    },
    "o": {
     "en": [
      "To decide when a lead is ready for sales",
      "To send more emails",
      "To replace the CRM"
     ],
     "zh": [
      "判断线索什么时候可以交给销售",
      "发更多邮件",
      "取代 CRM"
     ]
    },
    "a": 0,
    "e": {
     "en": "Marketing passes a lead on when the score shows enough interest, not after a single touch.",
     "zh": "营销是在打分显示足够兴趣时才交接，而不是接触一次就交。"
    }
   },
   {
    "q": {
     "en": "What's the right way to think about tools?",
     "zh": "怎样看待工具才对？"
    },
    "o": {
     "en": [
      "The tools are the skill",
      "Tools are infrastructure that makes strategy executable",
      "Learn every tool equally"
     ],
     "zh": [
      "工具本身就是技能",
      "工具是让策略能落地的基础设施",
      "每个工具都学一遍"
     ]
    },
    "a": 1,
    "e": {
     "en": "Know the tools, but know what they're for.",
     "zh": "要懂工具，更要懂它们是拿来做什么的。"
    }
   }
  ],
  "deeper": [
   {
    "en": "marketo-lead-scoring-basics",
    "zh": "zh-61.html",
    "t_zh": "美国B2B营销自动化之Marketo"
   },
   {
    "en": "b2b-marketing-tools-stack",
    "zh": "zh-44.html",
    "t_zh": "干货：B2B营销的热门工具"
   },
   {
    "en": "ai-marketing-tools-b2b-uses",
    "zh": "zh-90.html",
    "t_zh": "AI in Marketing 的应用工具"
   }
  ],
  "tools": [
   "tools-and-automation"
  ]
 },
 {
  "id": "measure-and-attribute",
  "minutes": 20,
  "interactive": "attribution/index.html",
  "title": {
   "en": "Measure and attribute",
   "zh": "衡量与归因"
  },
  "why": {
   "en": "The biggest challenge for chief marketing officers (CMOs) and marketing managers is proving what marketing adds to sales. This module describes Salesforce CRM. In Salesforce, attribution usually breaks for process reasons, not tool reasons: sources left blank, prospects uploaded as Contacts, and Contact Roles nobody fills in.",
   "zh": "首席营销官（CMO）和营销经理面临的最大挑战，是证明营销对销售到底有多大帮助。这一模块讲的是 Salesforce CRM。在 Salesforce 里，归因通常不是因为工具不好才断掉，而是流程问题：来源没填、潜在客户被当成 Contact 上传、没有人去加 Contact Role。"
  },
  "ideas": {
   "en": [
    "Everything here applies to Salesforce CRM. Other CRMs, such as Microsoft Dynamics, use different names for the same ideas.",
    "Lead Source is where attribution starts. Standardize the options so the whole team uses the same wording.",
    "Capture UTM tracking tags in custom fields. A hidden field on the form copies them into Salesforce without the visitor seeing it.",
    "Create a Salesforce Campaign for anything that gates content or captures an email: a form, webinar, event, ad or asset download. People who engage are added as Campaign Members.",
    "Campaign Influence 1.0 credits the last campaign that touched the lead (last touch). Customizable Campaign Influence adds first touch, even distribution and custom models.",
    "A Contact Role on the Opportunity links the person to the deal. Without it, the campaign touch can't reach the deal.",
    "Audit monthly: Opportunities with no campaign, and leads with a blank Lead Source."
   ],
   "zh": [
    "这里讲的所有内容都适用于 Salesforce CRM。其他 CRM，比如 Microsoft Dynamics，对同样的概念会用不同的名字。",
    "Lead Source 是归因的起点。把选项标准化，让全团队用同样的口径。",
    "用自定义字段记录 UTM 追踪参数。表单里的隐藏字段会在访客看不到的情况下，把 UTM 复制进 Salesforce。",
    "凡是需要留邮箱才能获取内容、或能抓到邮箱的，都建一个 Salesforce Campaign：表单、网络研讨会、活动、广告、资料下载。参与的人加进去，成为 Campaign Member。",
    "Campaign Influence 1.0 把功劳给最后接触的活动（末次接触）。Customizable Campaign Influence 增加了首次接触、平均分配和自定义模型。",
    "Opportunity 上的 Contact Role 把人和这笔订单连起来。没有它，活动的接触就碰不到订单。",
    "每个月做一次检查：没有关联活动的 Opportunity，以及 Lead Source 为空的 Lead。"
   ]
  },
  "real": {
   "en": "Marketing works all quarter and finds almost no Opportunities in the system. They aren't really missing. Salespeople often don't want to open an Opportunity early, because if it doesn't close, their win rate looks worse.",
   "zh": "营销忙了一整个季度，却发现系统里几乎没什么 Opportunity。它们不是真的没有，而是销售往往不想太早建 Opportunity，因为没成交会让赢单率变难看。"
  },
  "todo": {
   "en": [
    "Open the interactive lessons below and break the chain on purpose.",
    "Check that your Lead Source options are standardized.",
    "Check that new prospects enter as Leads, not Contacts.",
    "Check that Opportunities at the proposal stage have Contact Roles.",
    "Put a monthly data audit on the calendar."
   ],
   "zh": [
    "打开下面的互动课，故意把链条弄断，看看会怎样。",
    "检查你们的 Lead Source 选项是否已标准化。",
    "检查新的潜在客户是不是以 Lead 而不是 Contact 进入。",
    "检查提案阶段的 Opportunity 是否都有 Contact Role。",
    "在日历上加一个每月的数据检查。"
   ]
  },
  "quiz": [
   {
    "q": {
     "en": "Which record links a person to a specific deal?",
     "zh": "哪个记录把“人”和“某笔订单”连起来？"
    },
    "o": {
     "en": [
      "Campaign Member",
      "Lead Source",
      "Contact Role"
     ],
     "zh": [
      "Campaign Member",
      "Lead Source",
      "Contact Role"
     ]
    },
    "a": 2,
    "e": {
     "en": "The Campaign Member ties the person to the campaign. The Contact Role ties them to the Opportunity.",
     "zh": "Campaign Member 把人和活动连起来，Contact Role 把人和 Opportunity 连起来。"
    }
   },
   {
    "q": {
     "en": "What does Campaign Influence 1.0 use by default?",
     "zh": "Campaign Influence 1.0 默认用什么方式？"
    },
    "o": {
     "en": [
      "Last touch",
      "Even distribution",
      "No attribution"
     ],
     "zh": [
      "末次接触",
      "平均分配",
      "不做归因"
     ]
    },
    "a": 0,
    "e": {
     "en": "It fills Primary Campaign Source with the last campaign that touched the lead. Customizable Campaign Influence adds more models.",
     "zh": "它把最后接触的活动填进 Primary Campaign Source。Customizable Campaign Influence 提供更多模型。"
    }
   },
   {
    "q": {
     "en": "What does a hidden field on a form do?",
     "zh": "表单里的隐藏字段是做什么的？"
    },
    "o": {
     "en": [
      "Hides the form from visitors",
      "Copies UTM values into Salesforce without the visitor seeing it",
      "Blocks spam"
     ],
     "zh": [
      "把表单对访客隐藏",
      "在访客看不到的情况下，把 UTM 值复制进 Salesforce",
      "拦截垃圾信息"
     ]
    },
    "a": 1,
    "e": {
     "en": "It reads the UTMs from the page address and passes them to custom Lead fields.",
     "zh": "它从网页地址里读出 UTM，再传给 Lead 上的自定义字段。"
    }
   }
  ],
  "deeper": [
   {
    "en": "salesforce-marketing-attribution",
    "zh": "salesforce-marketing-attribution-zh.html",
    "t_zh": "用Salesforce证明Marketing对Sales的贡献"
   },
   {
    "en": "salesforce-contact-role-attribution",
    "zh": "salesforce-contact-role-attribution-zh.html",
    "t_zh": "用Salesforce做Multi-touch Attribution，最关键的一环"
   },
   {
    "en": "measuring-b2b-marketing-value",
    "zh": "zh-58.html",
    "t_zh": "如何衡量B2B营销的价值"
   }
  ],
  "tools": [
   "credit-chain"
  ]
 },
 {
  "id": "run-the-team",
  "minutes": 12,
  "title": {
   "en": "Marketing, sales and SDRs working together",
   "zh": "营销、销售和 SDR 怎么配合"
  },
  "why": {
   "en": "Pipeline is never only marketing's problem. Marketing brings in the lead, a sales development rep (SDR) qualifies it, and sales closes it. When any handoff is unclear, leads fall through the gap and each team blames the other.",
   "zh": "销售管道从来不只是营销一个部门的问题。营销带来线索，销售开发代表（Sales Development Rep，SDR）筛选线索，销售负责成交。只要有一个交接不清楚，线索就会掉进缝隙里，各个团队还会互相怪罪。"
  },
  "ideas": {
   "en": [
    "Start with a shared goal. Marketing, SDRs and sales work best when they are measured on the same thing: how pipeline moves from stage to stage, not on who generated more leads or who closed more.",
    "Write down the definitions. What is a marketing qualified lead (MQL), a sales accepted lead (SAL) and a sales qualified lead (SQL)? Who decides? Every company defines them differently, so agree yours before any campaign, along with the target account list in Salesforce.",
    "The SDR sits in the middle. They follow up on MQLs, qualify the person, book meetings for sales, and convert the Lead, creating the Opportunity in the same step.",
    "Agree the handoff rules in writing: who follows up, how fast, what status the lead gets, and what happens if nobody acts.",
    "Close the loop. Sales and SDRs tell marketing which leads were good and which were poor, and why. Marketing uses that to change who it targets. A short monthly lead-quality review does more than any new tool.",
    "Track pipeline progression together, in the same reports. Marketing operations and sales operations keep the marketing CRM and the sales CRM in sync, so everyone reads the same numbers.",
    "Some friction between marketing and sales is normal. How it gets managed depends on whether they share a leader, shared metrics and a regular meeting."
   ],
   "zh": [
    "先有共同目标。营销、SDR 和销售如果衡量的是同一件事，也就是销售管道怎么一个阶段一个阶段往前走，而不是谁带来的线索多、谁成交得多，配合起来最顺。",
    "把定义写下来。什么是营销合格线索（Marketing Qualified Lead，MQL）、销售接受线索（Sales Accepted Lead，SAL）和销售合格线索（Sales Qualified Lead，SQL）？由谁来判断？每家公司的定义都不一样，所以在做任何活动之前就要约定好，同时把目标账户名单放进 Salesforce。",
    "SDR 站在营销和销售中间：跟进 MQL、判断这个人是否合格、帮销售约会议，并负责转化 Lead，在同一步里创建 Opportunity。",
    "把交接规则写下来：谁来跟进、多快跟进、线索给什么状态，以及没人跟进时怎么办。",
    "形成反馈闭环。销售和 SDR 告诉营销哪些线索好、哪些差，以及原因，营销据此调整要触达的人群。每月做一次简短的线索质量复盘，比换任何工具都有用。",
    "一起追踪销售管道的推进，看同一份报表。营销运营和销售运营负责让营销 CRM 和销售 CRM 保持同步，大家看到的才是同一组数字。",
    "营销和销售之间有些摩擦很正常。怎么处理，取决于他们有没有共同的领导、共同的指标和固定的例会。"
   ]
  },
  "real": {
   "en": "Most pipeline problems I've diagnosed start with no shared definitions. A lead that marketing calls qualified and sales calls junk is usually a definitions and handoff problem, not a people problem.",
   "zh": "我诊断过的大多数管道问题，都是从没有共同定义开始的。营销说合格、销售说是垃圾的线索，通常是定义和交接的问题，而不是人的问题。"
  },
  "todo": {
   "en": [
    "Meet your sales and SDR counterparts and agree the MQL, SAL and SQL definitions.",
    "Agree the target account list and where it lives.",
    "Write down the handoff rules: who follows up, how fast, and what status the lead gets.",
    "Set up a monthly lead-quality review where sales and SDRs give marketing feedback.",
    "Pick one pipeline report that marketing, SDRs and sales all use."
   ],
   "zh": [
    "和你对应的销售、SDR 负责人见面，约定 MQL、SAL 和 SQL 的定义。",
    "约定目标账户名单，以及它放在哪里。",
    "写下交接规则：谁来跟进、多快跟进、线索给什么状态。",
    "建立每月一次的线索质量复盘，让销售和 SDR 给营销反馈。",
    "选一份营销、SDR 和销售都在用的销售管道报表。"
   ]
  },
  "quiz": [
   {
    "q": {
     "en": "What should you do before running any campaign?",
     "zh": "在做任何活动之前，应该先做什么？"
    },
    "o": {
     "en": [
      "Agree with sales and SDRs on target accounts, MQL, SAL and SQL",
      "Buy ad inventory",
      "Hire an agency"
     ],
     "zh": [
      "和销售、SDR 约定目标账户、MQL、SAL 和 SQL",
      "买广告位",
      "请一家 agency"
     ]
    },
    "a": 0,
    "e": {
     "en": "Most pipeline problems I've diagnosed start with no shared definitions.",
     "zh": "我诊断过的大多数管道问题，都是从没有共同定义开始的。"
    }
   },
   {
    "q": {
     "en": "Marketing says a lead is qualified, but sales ignores it. What should you check first?",
     "zh": "营销说一条线索合格，销售却不理它。应该先查什么？"
    },
    "o": {
     "en": [
      "Whether the definitions and handoff rules were agreed and written down",
      "Replace the sales team",
      "Send sales more leads"
     ],
     "zh": [
      "定义和交接规则有没有约定并写下来",
      "换掉销售团队",
      "给销售更多线索"
     ]
    },
    "a": 0,
    "e": {
     "en": "Most of the time it is a definitions and handoff problem, so fix that before blaming people.",
     "zh": "大多数时候是定义和交接的问题，先解决这个，再谈谁的责任。"
    }
   },
   {
    "q": {
     "en": "What does the SDR do between marketing and sales?",
     "zh": "SDR 在营销和销售之间做什么？"
    },
    "o": {
     "en": [
      "Follow up on leads, qualify them, book meetings and convert the Lead",
      "Run the paid ads",
      "Maintain the Salesforce reports"
     ],
     "zh": [
      "跟进线索、判断是否合格、约会议并转化 Lead",
      "运营付费广告",
      "维护 Salesforce 报表"
     ]
    },
    "a": 0,
    "e": {
     "en": "Without this function, qualification falls on marketing or on sales reps who should be closing.",
     "zh": "没有这个职能，筛选线索的活儿就会落到营销，或本该专心成交的销售身上。"
    }
   }
  ],
  "deeper": [
   {
    "en": "b2b-marketer-pipeline-challenges-playbook",
    "zh": "zh-46.html",
    "t_zh": "B2B营销人的挑战与突破（一）"
   },
   {
    "en": "b2b-team-roles-salesforce-pipeline",
    "zh": "b2b-team-roles-salesforce-pipeline.html",
    "t_zh": "B2B Marketing的上下游"
   },
   {
    "en": "salesforce-marketing-attribution",
    "zh": "salesforce-marketing-attribution-zh.html",
    "t_zh": "用Salesforce证明Marketing对Sales的贡献"
   }
  ],
  "tools": [
   "handoff-who"
  ]
 },
 {
  "id": "thirty-day-plan",
  "minutes": 15,
  "plan": true,
  "title": {
   "en": "Your 30-day plan",
   "zh": "你的 30 天行动计划"
  },
  "why": {
   "en": "Knowing it isn't the same as doing it. This plan turns the nine modules into four weeks of small, concrete steps. Print it or save it as a PDF and tick things off.",
   "zh": "知道不等于做到。这份计划把前九个模块拆成四周的小步骤，你可以打印出来，或存成 PDF，一项项打勾。"
  },
  "ideas": {
   "en": [
    "Week 1: understand how your company really works.",
    "Week 2: map your channels and standardize your naming.",
    "Week 3: fix the handoffs between marketing, sales development reps (SDRs) and sales.",
    "Week 4: set up measurement and review what you learned."
   ],
   "zh": [
    "第 1 周：弄清楚你们公司实际是怎么运转的。",
    "第 2 周：梳理渠道，并统一命名规范。",
    "第 3 周：理顺营销、销售开发代表（Sales Development Rep，SDR）和销售之间的交接。",
    "第 4 周：搭好衡量，并回顾你学到了什么。"
   ]
  },
  "real": {
   "en": "This plan is built from the six modules, not from a template. Adjust it to your company's size and tools.",
   "zh": "这份计划是从前九个模块整理出来的，不是通用模板。请根据你们公司的规模和工具做调整。"
  },
  "weeks": [
   {
    "title": {
     "en": "Week 1: Understand",
     "zh": "第 1 周：弄清楚现状"
    },
    "items": {
     "en": [
      "Write down the marketing qualified lead (MQL), sales accepted lead (SAL) and sales qualified lead (SQL) definitions.",
      "Draw who owns each step from campaign to closed deal.",
      "Find out where SDRs report.",
      "List your tool stack by category."
     ],
     "zh": [
      "写下营销合格线索（Marketing Qualified Lead，MQL）、销售接受线索（Sales Accepted Lead，SAL）、销售合格线索（Sales Qualified Lead，SQL）的定义。",
      "画出从活动到成交，每一步由谁负责。",
      "弄清楚 SDR 汇报给谁。",
      "按类别列出你的工具栈。"
     ]
    }
   },
   {
    "title": {
     "en": "Week 2: Channels and naming",
     "zh": "第 2 周：渠道与命名"
    },
    "items": {
     "en": [
      "Map every channel to a funnel stage.",
      "Label your ten best content assets TOFU, MOFU or BOFU and find the gap.",
      "Write one naming standard for your UTM tracking tags.",
      "Agree the target account list with sales.",
      "Create a Salesforce Campaign for every form, event, ad and asset download that captures an email.",
      "Set up retargeting pools."
     ],
     "zh": [
      "把每个渠道对应到漏斗阶段。",
      "把你最好的十份内容标上 TOFU、MOFU 或 BOFU，找出缺口。",
      "给 UTM 追踪参数写一份统一的命名规范。",
      "和销售约定目标账户名单。",
      "为每个收集邮箱的表单、活动、广告和资料下载，都建一个 Salesforce Campaign。",
      "建好 retargeting 人群池。"
     ]
    }
   },
   {
    "title": {
     "en": "Week 3: Handoffs",
     "zh": "第 3 周：交接"
    },
    "items": {
     "en": [
      "Write a simple lead scoring model and a hand-to-sales score.",
      "Make sure new prospects enter as Leads.",
      "Name one person to own the Convert step (Lead to Contact, plus the Opportunity), usually an SDR or sales.",
      "Make Contact Roles required by the proposal stage."
     ],
     "zh": [
      "写一个简单的线索打分（lead scoring）模型，并定下交给销售的分数线。",
      "确保新的潜在客户以 Lead 进入。",
      "指定一个人负责 Convert（把 Lead 转成 Contact 并创建 Opportunity），通常是 SDR 或销售。",
      "在提案阶段要求加上 Contact Role。"
     ]
    }
   },
   {
    "title": {
     "en": "Week 4: Measure and review",
     "zh": "第 4 周：衡量与回顾"
    },
    "items": {
     "en": [
      "Standardize Lead Source options.",
      "Run the first monthly data audit and write down each fix, the owner and the date.",
      "Run the Campaign Influence report and note what's missing.",
      "Write three things you'll change next month."
     ],
     "zh": [
      "标准化 Lead Source 选项。",
      "做第一次每月数据检查，写下每一项的修复方案、负责人和日期。",
      "跑一次 Campaign Influence 报表，记下缺了什么。",
      "写下下个月要改变的三件事。"
     ]
    }
   }
  ],
  "quiz": [],
  "deeper": [
   {
    "en": "b2b-marketing-resources-books-podcasts-linkedin",
    "zh": "zh-36.html",
    "t_zh": "数据营销人必读的一些好书"
   },
   {
    "en": "marketing-newsletters-to-read",
    "zh": "zh-60.html",
    "t_zh": "美国营销人必读的新闻媒体Newsletters"
   }
  ],
  "tools": []
 }
]
''')
