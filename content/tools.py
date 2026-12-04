"""Hands-on activities and animated diagrams. English and 中文.
All companies, people and numbers are made up for teaching."""
import json

TOOLS = json.loads(r'''
{
 "how-b2b-works": {
  "kind": "match",
  "title": {
   "en": "Which software holds what? Match each job to the right system",
   "zh": "哪个软件管什么？把每项工作对应到正确的系统"
  },
  "teams": {
   "en": [
    "Marketing CRM (Marketo, HubSpot, Pardot)",
    "Sales CRM (Salesforce, Microsoft Dynamics)",
    "Both, kept in sync"
   ],
   "zh": [
    "营销 CRM（Marketo、HubSpot、Pardot）",
    "销售 CRM（Salesforce、Microsoft Dynamics）",
    "两者，保持同步"
   ]
  },
  "tasks": [
   {
    "t": {
     "en": "Scores leads on how they engage with your content",
     "zh": "根据线索对内容的互动程度打分"
    },
    "a": 0,
    "e": {
     "en": "Lead scoring is set up in the marketing CRM, for example in Marketo or HubSpot.",
     "zh": "线索打分（lead scoring）是在营销 CRM里设置的，比如 Marketo 或 HubSpot。"
    }
   },
   {
    "t": {
     "en": "Runs email nurture sequences and forms",
     "zh": "运行邮件培育序列和表单"
    },
    "a": 0,
    "e": {
     "en": "The marketing CRM manages campaigns, forms, nurture emails and leads.",
     "zh": "营销 CRM管理活动、表单、培育邮件（nurturing email）和线索。"
    }
   },
   {
    "t": {
     "en": "Holds the pipeline and the Opportunities",
     "zh": "存放销售管道和 Opportunity"
    },
    "a": 1,
    "e": {
     "en": "The pipeline lives in the sales CRM, usually Salesforce.",
     "zh": "销售管道存放在销售 CRM 里，通常是 Salesforce。"
    }
   },
   {
    "t": {
     "en": "Holds account and customer data",
     "zh": "存放客户账户和客户数据"
    },
    "a": 1,
    "e": {
     "en": "Salesforce holds the pipeline, accounts, and customer and prospect data.",
     "zh": "Salesforce 存放销售管道、客户账户，以及客户和潜在客户的数据。"
    }
   },
   {
    "t": {
     "en": "Is a key source for the pipeline reporting dashboards",
     "zh": "是销售管道报表看板的关键数据来源"
    },
    "a": 1,
    "e": {
     "en": "That's why Salesforce data powers so many of the dashboards used in reporting.",
     "zh": "这就是为什么 Salesforce 的数据支撑着许多报表看板。"
    }
   },
   {
    "t": {
     "en": "Needs the same Lead record in both places",
     "zh": "同一条 Lead 记录需要在两边都有"
    },
    "a": 2,
    "e": {
     "en": "The marketing CRM and the sales CRM sync leads between them, so the two have to match.",
     "zh": "营销 CRM和销售 CRM 之间会同步线索，所以两边必须对得上。"
    }
   }
  ],
  "right": {
   "en": "Right",
   "zh": "答对了"
  },
  "wrong": {
   "en": "Not quite",
   "zh": "不太对"
  },
  "score": {
   "en": "You matched",
   "zh": "你答对了"
  },
  "of": {
   "en": "of",
   "zh": "/"
  },
  "reset": {
   "en": "Try again",
   "zh": "重新来"
  }
 },
 "teams-map": {
  "kind": "teams",
  "title": {
   "en": "Team map: click a team to see what it does and who it typically works with",
   "zh": "团队地图：点击一个团队，看看它做什么、通常和谁合作"
  },
  "rows": [
   {
    "en": "Plan",
    "zh": "规划"
   },
   {
    "en": "Create demand",
    "zh": "创造需求"
   },
   {
    "en": "Systems",
    "zh": "系统"
   },
   {
    "en": "Sell",
    "zh": "销售"
   },
   {
    "en": "Measure",
    "zh": "衡量"
   }
  ],
  "nodes": [
   {
    "id": "pm",
    "row": 0,
    "n": {
     "en": "Product management",
     "zh": "产品管理"
    },
    "d": {
     "en": "Tells the company what's being built, which features ship and what the priorities are. Hands that to product marketing.",
     "zh": "告诉公司在做什么产品、哪些功能上线、优先级是什么，并交给产品营销。"
    },
    "w": [
     "pmm"
    ]
   },
   {
    "id": "pmm",
    "row": 0,
    "n": {
     "en": "Product marketing",
     "zh": "产品营销"
    },
    "d": {
     "en": "Turns product updates into go-to-market strategy: audience research, competitive analysis, positioning and messaging. Talks to sales and customer success.",
     "zh": "把产品更新变成 go-to-market 策略：受众研究、竞品分析、定位和信息。会和销售、客户成功沟通。"
    },
    "w": [
     "pm",
     "dg",
     "content",
     "sales"
    ]
   },
   {
    "id": "dg",
    "row": 1,
    "n": {
     "en": "Demand generation / growth",
     "zh": "需求生成 / 增长营销"
    },
    "d": {
     "en": "Brings in leads through campaigns across paid and organic channels. Works closely with sales, SDRs, agencies and outside vendors to generate pipeline.",
     "zh": "通过付费和自然渠道的活动带来线索。和销售、SDR、agency 以及外部供应商紧密合作，产生销售管道。"
    },
    "w": [
     "pmm",
     "paid",
     "content",
     "field",
     "ops",
     "sdr",
     "sales",
     "analytics"
    ]
   },
   {
    "id": "paid",
    "row": 1,
    "n": {
     "en": "Paid media",
     "zh": "付费媒体"
    },
    "d": {
     "en": "Runs channels like paid search and paid social. After budgets are set, takes the brief and decides the strategy, keywords and bidding for the channel.",
     "zh": "运营付费搜索、付费社媒等渠道。预算定下来之后，拿到 brief，再决定渠道的策略、关键词和出价。"
    },
    "w": [
     "dg",
     "ops",
     "content"
    ]
   },
   {
    "id": "content",
    "row": 1,
    "n": {
     "en": "Content and PR",
     "zh": "内容与公关"
    },
    "d": {
     "en": "Blog posts, whitepapers, press releases, webinars and social content, plus the editorial calendar. PR builds relationships with the trade press.",
     "zh": "博客、白皮书、新闻稿、网络研讨会和社媒内容，以及内容日历。公关负责维护和行业媒体的关系。"
    },
    "w": [
     "pmm",
     "dg",
     "paid"
    ]
   },
   {
    "id": "field",
    "row": 1,
    "n": {
     "en": "Field / event marketing",
     "zh": "现场 / 活动营销"
    },
    "d": {
     "en": "Works directly with sales to generate leads in specific regions or industries, through events and conferences. Works closely with marketing operations and analytics to track how well each event performs.",
     "zh": "直接和销售配合，通过活动和会议，在特定地区或行业里获取线索。并和营销运营、数据分析紧密合作，追踪每场活动的效果。"
    },
    "w": [
     "dg",
     "sales",
     "ops",
     "analytics"
    ]
   },
   {
    "id": "ops",
    "row": 2,
    "n": {
     "en": "Marketing operations",
     "zh": "营销运营"
    },
    "d": {
     "en": "Makes the infrastructure work: CRM integrations (working with sales operations to connect the marketing CRM and the sales CRM), lead scoring, automation workflows and the reporting dashboards. Without it, demand gen is flying blind.",
     "zh": "让基础设施跑起来：CRM 集成（和销售运营一起打通营销 CRM 与销售 CRM 两个数据库）、线索打分（lead scoring）、自动化流程和报表看板。没有它，需求生成就是闭着眼睛飞。"
    },
    "w": [
     "dg",
     "paid",
     "mapp",
     "crm",
     "analytics",
     "sdr",
     "sops",
     "field"
    ]
   },
   {
    "id": "mapp",
    "row": 2,
    "n": {
     "en": "Marketing CRM",
     "zh": "营销 CRM"
    },
    "d": {
     "en": "Marketo, HubSpot or Pardot. Also called marketing automation software. Manages leads, campaigns, forms, nurture emails and lead scoring.",
     "zh": "Marketo、HubSpot 或 Pardot，也叫营销自动化工具。管理线索、活动、表单、培育邮件（nurturing email）和线索打分（lead scoring）。"
    },
    "w": [
     "ops",
     "crm"
    ]
   },
   {
    "id": "crm",
    "row": 2,
    "n": {
     "en": "Sales CRM",
     "zh": "销售 CRM"
    },
    "d": {
     "en": "Usually Salesforce, or Microsoft Dynamics. Holds the pipeline, accounts, and customer and prospect data, and is a key source for the reporting dashboards. Leads sync with the marketing CRM.",
     "zh": "通常是 Salesforce，或 Microsoft Dynamics。存放销售管道、客户账户，以及客户和潜在客户的数据，是报表看板的关键数据来源。线索会和营销 CRM同步。"
    },
    "w": [
     "mapp",
     "ops",
     "sdr",
     "sales",
     "sops",
     "analytics"
    ]
   },
   {
    "id": "sdr",
    "row": 3,
    "n": {
     "en": "SDR",
     "zh": "SDR"
    },
    "d": {
     "en": "Sales development reps qualify leads for sales, through inbound follow-up and outbound prospecting, and often convert qualified Leads into Contacts.",
     "zh": "销售开发代表为销售筛选线索，既跟进入站线索，也主动外呼，并常常负责把合格的 Lead 转化成 Contact。"
    },
    "w": [
     "dg",
     "sales",
     "crm",
     "ops",
     "sops"
    ]
   },
   {
    "id": "sales",
    "row": 3,
    "n": {
     "en": "Sales",
     "zh": "销售"
    },
    "d": {
     "en": "Takes the meeting, runs the demo and moves the Opportunity to close.",
     "zh": "接手会议、做演示，并推进 Opportunity 到成交。"
    },
    "w": [
     "sdr",
     "sops",
     "crm",
     "dg",
     "field",
     "pmm"
    ]
   },
   {
    "id": "sops",
    "row": 3,
    "n": {
     "en": "Sales operations",
     "zh": "销售运营"
    },
    "d": {
     "en": "Keeps Salesforce, the pipeline stages and the reports in order, so sales can focus on selling.",
     "zh": "让 Salesforce、销售管道阶段和报表保持有序，销售才能专心卖东西。"
    },
    "w": [
     "sales",
     "crm",
     "sdr",
     "ops"
    ]
   },
   {
    "id": "analytics",
    "row": 4,
    "n": {
     "en": "Marketing analytics",
     "zh": "营销数据分析"
    },
    "d": {
     "en": "Measures campaign performance, attributes revenue to marketing and builds the reporting. In a mature org it sits at the center of everything.",
     "zh": "衡量活动表现、把收入归因到营销活动，并搭建报表。在成熟的组织里，它处在一切的中心。"
    },
    "w": [
     "ops",
     "crm",
     "dg",
     "field"
    ]
   }
  ],
  "pick": {
   "en": "Click a team",
   "zh": "点击一个团队"
  },
  "works": {
   "en": "Typically works with",
   "zh": "通常合作的对象"
  },
  "takeaway": {
   "en": "These links are typical, not a rule. Your company may split the jobs differently.",
   "zh": "这些连线是典型情况，不是规定。你们公司的分工可能不一样。"
  }
 },
 "teams-match": {
  "kind": "match",
  "title": {
   "en": "Who owns what? Match each job to a team",
   "zh": "谁负责什么？把每项工作对应到团队"
  },
  "teams": {
   "en": [
    "Marketing",
    "Marketing Ops",
    "SDR",
    "Sales",
    "Sales Ops"
   ],
   "zh": [
    "营销",
    "营销运营",
    "SDR",
    "销售",
    "Sales Ops"
   ]
  },
  "tasks": [
   {
    "t": {
     "en": "Runs campaigns and vets leads into MQLs",
     "zh": "跑营销活动，并把线索筛成 MQL"
    },
    "a": 0,
    "e": {
     "en": "Marketing runs the campaigns and decides who counts as a marketing qualified lead.",
     "zh": "营销负责跑活动，并决定谁算营销合格线索。"
    }
   },
   {
    "t": {
     "en": "Builds lead scoring rules and the Salesforce sync",
     "zh": "搭建线索打分（lead scoring）规则和 Salesforce 同步"
    },
    "a": 1,
    "e": {
     "en": "Marketing decides which campaigns to run. Marketing Ops decides which tools to use and makes it all work.",
     "zh": "营销决定做哪些活动，营销运营决定用哪些工具并让它跑通。"
    }
   },
   {
    "t": {
     "en": "Follows up MQLs, qualifies them and books the first meeting",
     "zh": "跟进 MQL，筛选合格后约第一场会议"
    },
    "a": 2,
    "e": {
     "en": "SDRs sit between marketing and sales. They turn MQLs into sales accepted leads.",
     "zh": "SDR 夹在营销和销售之间，把 MQL 变成销售接受的线索。"
    }
   },
   {
    "t": {
     "en": "Runs the demo and pushes the Opportunity to close",
     "zh": "做产品演示，推进 Opportunity 到成交"
    },
    "a": 3,
    "e": {
     "en": "Sales takes the meeting, does the demo and moves the deal through the stages.",
     "zh": "销售接手会议、做演示，并推进订单走完各个阶段。"
    }
   },
   {
    "t": {
     "en": "Keeps pipeline stages and reports accurate in Salesforce",
     "zh": "让 Salesforce 里的阶段和报表保持准确"
    },
    "a": 4,
    "e": {
     "en": "Sales can focus on selling while Sales Ops keeps the data from getting messy.",
     "zh": "销售可以专心卖东西，Sales Ops 负责让数据不乱。"
    }
   },
   {
    "t": {
     "en": "Presses Convert on a qualified Lead",
     "zh": "对合格的 Lead 点击 Convert"
    },
    "a": 2,
    "e": {
     "en": "In my setup the SDR owned this step. Sales reps rarely have time for it and may not know why it matters, and Convert is what keeps the source chain intact.",
     "zh": "在我的做法里由 SDR 负责这一步。销售通常没时间，也不一定知道它的重要性，而 Convert 正是保留来源链条的关键。"
    }
   }
  ],
  "right": {
   "en": "Right",
   "zh": "答对了"
  },
  "wrong": {
   "en": "Not quite",
   "zh": "不太对"
  },
  "score": {
   "en": "You matched",
   "zh": "你答对了"
  },
  "of": {
   "en": "of",
   "zh": "/"
  },
  "reset": {
   "en": "Try again",
   "zh": "重新来"
  }
 },
 "pick-the-channels": {
  "kind": "scenarios",
  "title": {
   "en": "Channel matchmaker: which channel fits the job?",
   "zh": "渠道配对：哪个渠道适合这件事？"
  },
  "channels": {
   "en": [
    "LinkedIn Ads",
    "Google Search Ads",
    "ZoomInfo programmatic display",
    "Association webinar",
    "Retargeting"
   ],
   "zh": [
    "LinkedIn Ads",
    "Google 搜索广告",
    "ZoomInfo programmatic display",
    "行业协会 webinar",
    "Retargeting"
   ]
  },
  "items": [
   {
    "t": {
     "en": "Reach people by job title, like Directors of IT, at companies of a certain size.",
     "zh": "按职位触达人群，比如某个规模公司的 IT 总监。"
    },
    "a": [
     0
    ],
    "e": {
     "en": "LinkedIn targets by job title, company, industry and company size.",
     "zh": "LinkedIn 可以按职位、公司、行业和规模定向。"
    }
   },
   {
    "t": {
     "en": "Reach people who are actively searching for a solution right now.",
     "zh": "触达此刻正在主动搜索解决方案的人。"
    },
    "a": [
     1
    ],
    "e": {
     "en": "Google works on keywords and search intent. It catches people in the middle and bottom of the funnel.",
     "zh": "Google 基于关键词和搜索意图，可以接住漏斗中部和底部的人。"
    }
   },
   {
    "t": {
     "en": "Serve ads straight at a locked list of target accounts.",
     "zh": "把广告直接投给一份锁定的目标账户名单。"
    },
    "a": [
     2,
     0
    ],
    "e": {
     "en": "ZoomInfo display is built for account-level targeting. LinkedIn can do it too when paired with ZoomInfo, so both are fine here.",
     "zh": "ZoomInfo display 就是为账户级定向设计的。LinkedIn 搭配 ZoomInfo 也能做，所以这里两个都算对。"
    }
   },
   {
    "t": {
     "en": "Borrow someone else's credibility to reach an audience you can't reach alone.",
     "zh": "借别人的信任背书，触达你自己触达不到的受众。"
    },
    "a": [
     3
    ],
    "e": {
     "en": "An industry association partnership is about third-party trust. Thought leadership webinars suit the top to middle of the funnel.",
     "zh": "与行业协会合作，本质是借第三方的信任背书。偏思想领导力的 webinar 适合漏斗顶部到中部。"
    }
   },
   {
    "t": {
     "en": "Bring back people who already watched your video ad or visited your site.",
     "zh": "把已经看过你视频广告、或访问过你网站的人再拉回来。"
    },
    "a": [
     4
    ],
    "e": {
     "en": "Retargeting pools come from video viewers, ad clickers, site visitors and your lead lists. It's what ties the channels together.",
     "zh": "retargeting 人群池来自看过视频的人、点过广告的人、访问过网站的人，以及你的线索名单，它是把渠道串起来的关键。"
    }
   }
  ],
  "right": {
   "en": "Right",
   "zh": "答对了"
  },
  "wrong": {
   "en": "Not quite",
   "zh": "不太对"
  },
  "score": {
   "en": "You matched",
   "zh": "你答对了"
  },
  "of": {
   "en": "of",
   "zh": "/"
  },
  "reset": {
   "en": "Try again",
   "zh": "重新来"
  }
 },
 "tools-and-automation": {
  "kind": "score",
  "title": {
   "en": "Lead scoring simulator. Change the points and watch who reaches sales",
   "zh": "线索打分（lead scoring）模拟器。调整分值，看谁能交给销售"
  },
  "intro": {
   "en": "Starting points come from the example in the Marketo article: registering is 20, attending adds 40, viewing other content adds 20, and about 100 means interested enough for sales. Everything here is made up.",
   "zh": "初始分值来自 Marketo 那篇文章里的例子：报名 20 分，到场再加 40 分，看其他内容再加 20 分，大约 100 分就说明兴趣足够交给销售。这里所有数据都是虚构的。"
  },
  "actions": {
   "en": [
    "Registered for the event",
    "Attended the event",
    "Viewed other content"
   ],
   "zh": [
    "报名了活动",
    "到场参加了活动",
    "看了其他内容"
   ]
  },
  "th": {
   "en": "Score needed to go to sales",
   "zh": "交给销售所需的分数"
  },
  "leads": [
   {
    "n": "Maya",
    "r": 1,
    "a": 1,
    "v": 2
   },
   {
    "n": "Ben",
    "r": 1,
    "a": 0,
    "v": 0
   },
   {
    "n": "Chloe",
    "r": 1,
    "a": 1,
    "v": 0
   },
   {
    "n": "Dev",
    "r": 0,
    "a": 0,
    "v": 3
   },
   {
    "n": "Elena",
    "r": 1,
    "a": 1,
    "v": 3
   }
  ],
  "lead": {
   "en": "Lead",
   "zh": "线索"
  },
  "did": {
   "en": "Did",
   "zh": "行为"
  },
  "pts": {
   "en": "Score",
   "zh": "得分"
  },
  "toSales": {
   "en": "Send to sales",
   "zh": "交给销售"
  },
  "nurture": {
   "en": "Keep nurturing",
   "zh": "继续培育"
  },
  "warn": {
   "en": "Passes on one kind of action only. Is that enough interest?",
   "zh": "只靠一种行为就过线了，这样的兴趣够吗？"
  },
  "views": {
   "en": "content views",
   "zh": "次内容浏览"
  },
  "summary": {
   "en": "leads go to sales",
   "zh": "条线索交给销售"
  },
  "takeaway": {
   "en": "Set the threshold too low and sales gets leads who aren't ready. Set it too high and good leads wait. Check the leads near the line.",
   "zh": "分数线太低，销售会拿到没准备好的线索；太高，好线索又被压着。重点看分数线附近的那些线索。"
  }
 },
 "run-the-team": {
  "kind": "chooser",
  "title": {
   "en": "Which marketing help do you need?",
   "zh": "你需要哪种营销帮手？"
  },
  "qs": [
   {
    "q": {
     "en": "Where is the company?",
     "zh": "公司处在什么阶段？"
    },
    "o": {
     "en": [
      "Still finding positioning",
      "Has real customers and budget"
     ],
     "zh": [
      "还在摸索定位",
      "已有真实客户和预算"
     ]
    }
   },
   {
    "q": {
     "en": "What do you need?",
     "zh": "你需要什么？"
    },
    "o": {
     "en": [
      "One specific task",
      "A team across several channels",
      "Someone to own marketing"
     ],
     "zh": [
      "一件具体的事",
      "一个跨多个渠道的团队",
      "一个能负责整个营销的人"
     ]
    }
   },
   {
    "q": {
     "en": "Can you give clear direction?",
     "zh": "你能给出明确的方向吗？"
    },
    "o": {
     "en": [
      "Yes",
      "Not really"
     ],
     "zh": [
      "能",
      "不太能"
     ]
    }
   },
   {
    "q": {
     "en": "What's the budget?",
     "zh": "预算是多少？"
    },
    "o": {
     "en": [
      "Limited, pay as you go",
      "A monthly retainer",
      "Can afford a full-time hire"
     ],
     "zh": [
      "有限，按需付费",
      "每月固定服务费",
      "可以负担全职员工"
     ]
    }
   }
  ],
  "res": {
   "early": {
    "h": {
     "en": "A contractor or small agency, scoped tightly",
     "zh": "用范围清晰的 contractor 或小 agency"
    },
    "b": {
     "en": "You're still figuring out positioning, so test what works without a long-term commitment. Once you have signal and budget, move to someone with real ownership.",
     "zh": "你还在摸索定位，先用不绑定长期的方式试出什么有效。等有了信号和预算，再换成真正有 ownership 的人。"
    }
   },
   "contractor": {
    "h": {
     "en": "A contractor or freelancer",
     "zh": "Contractor / 自由职业者"
    },
    "b": {
     "en": "A contractor works when the need is specific, the budget is limited and you can give clear direction. A landing page copywriter is a good example.",
     "zh": "需求具体、预算有限、而且你能给出明确方向时，contractor 很合适，比如找一个写落地页文案的人。"
    }
   },
   "nodir": {
    "h": {
     "en": "Be careful with a contractor, and consider an agency",
     "zh": "用 contractor 要谨慎，可以考虑 agency"
    },
    "b": {
     "en": "A contractor works best when you already know enough marketing to direct the work. Without that, a small agency brings a strategist and a team.",
     "zh": "contractor 最适合你自己懂得足够多、能指挥工作的时候。否则，小 agency 能带来策略人员和一个团队。"
    }
   },
   "agency": {
    "h": {
     "en": "A small agency on a retainer",
     "zh": "按月服务费的小 agency"
    },
    "b": {
     "en": "You're buying a team: strategist, account manager and specialists. Know what the retainer actually covers, since a small one won't move mountains.",
     "zh": "你买的是一个团队：策略、客户经理和专业人员。要弄清楚月费到底覆盖什么，因为很小的服务费不可能搬山。"
    }
   },
   "fulltime": {
    "h": {
     "en": "A full-time marketing hire",
     "zh": "一位全职营销"
    },
    "b": {
     "en": "It's the biggest up-front cost, but a skilled full-time marketer who understands your product and customers usually produces the best work over time.",
     "zh": "这是前期成本最高的选择，但一位懂你的产品和客户的全职营销，长期来看通常做得最好。"
    }
   },
   "mismatch": {
    "h": {
     "en": "Warning: full-time outcomes from part-time help",
     "zh": "提醒：想用兼职换全职的成果"
    },
    "b": {
     "en": "You want a team or an owner for marketing, but the budget is limited. A contractor billing 20 hours a month is not your marketing department, and a small retainer won't move mountains. Scope the outcome down, or raise the budget.",
     "zh": "你想要一个团队或一个能负责整个营销的人，但预算有限。每月只做 20 小时的 contractor 不是你的营销部门，小额月费的 agency 也搬不了山。要么缩小要的成果，要么提高预算。"
    }
   }
  },
  "reset": {
   "en": "Start over",
   "zh": "重新开始"
  },
  "result": {
   "en": "My suggestion",
   "zh": "我的建议"
  },
  "takeaway": {
   "en": "This is a rule of thumb from my own experience, not a formula. Check it against your actual situation.",
   "zh": "这是我自己经验总结的经验法则，不是公式，请结合你的实际情况判断。"
  }
 },
 "lead-journey": {
  "kind": "journey",
  "play": {
   "en": "Play",
   "zh": "播放"
  },
  "pause": {
   "en": "Pause",
   "zh": "暂停"
  },
  "miss": {
   "en": "If this step is skipped:",
   "zh": "如果跳过这一步："
  },
  "title": {
   "en": "Follow a lead from first click to a tracked customer",
   "zh": "跟着一条线索走：从第一次点击到被追踪的客户"
  },
  "steps": [
   {
    "n": {
     "en": "Fills in a form",
     "zh": "填写表单"
    },
    "d": {
     "en": "A visitor fills in a form after clicking an ad. The marketing CRM records the person as a lead, along with where they came from.",
     "zh": "访客点击广告后填写了表单。营销 CRM 把这个人记录为一条线索，并记下他是从哪里来的。"
    }
   },
   {
    "n": {
     "en": "Scored in the marketing CRM",
     "zh": "在营销 CRM 里打分"
    },
    "d": {
     "en": "The marketing CRM scores the lead on how they engage: registering, attending, viewing more content.",
     "zh": "营销 CRM 根据对方的互动程度给线索打分（lead scoring）：报名、到场、浏览更多内容。"
    }
   },
   {
    "n": {
     "en": "Synced to the sales CRM",
     "zh": "同步到销售 CRM"
    },
    "d": {
     "en": "When the lead is ready, it syncs to Salesforce (or Microsoft Dynamics) as a Lead, keeping its source and campaign.",
     "zh": "线索准备好之后，会作为 Lead 同步到 Salesforce（或 Microsoft Dynamics），并保留来源和所属活动。"
    }
   },
   {
    "n": {
     "en": "SDR qualifies it",
     "zh": "SDR 筛选"
    },
    "d": {
     "en": "An SDR follows up, qualifies the lead and books a meeting. Each company defines MQL, SAL and SQL differently.",
     "zh": "SDR 跟进并筛选线索，约好会议。每家公司对 MQL、SAL、SQL 的定义都不一样。"
    }
   },
   {
    "n": {
     "en": "Converted to a Contact",
     "zh": "转化成 Contact"
    },
    "d": {
     "en": "The SDR or sales team converts the Lead into a Contact and creates the Opportunity at the same time, so the source and campaign stay linked all the way to the deal.",
     "zh": "SDR 或销售团队把 Lead 转化成 Contact，同时创建 Opportunity，来源和所属活动就一路关联到订单，可以被追踪。"
    }
   },
   {
    "n": {
     "en": "Sales closes the deal",
     "zh": "销售成交"
    },
    "d": {
     "en": "Sales works the Opportunity to close, and the pipeline reports in Salesforce show where the deal came from.",
     "zh": "销售推进 Opportunity 直到成交，Salesforce 里的销售管道报表能显示这笔订单从哪里来。"
    }
   }
  ]
 },
 "gtm-line": {
  "kind": "journey",
  "play": {
   "en": "Play",
   "zh": "播放"
  },
  "pause": {
   "en": "Pause",
   "zh": "暂停"
  },
  "miss": {
   "en": "If this step is skipped:",
   "zh": "如果跳过这一步："
  },
  "title": {
   "en": "From strategy to results: who owns each step",
   "zh": "从策略到结果：每一步由谁负责"
  },
  "steps": [
   {
    "n": {
     "en": "Go-to-market strategy",
     "zh": "go-to-market 策略"
    },
    "d": {
     "en": "Owned by product marketing. Define the target audience and ideal customer profile, research the market and competitors, and set the value proposition, positioning and messaging.",
     "zh": "由产品营销负责。确定目标受众和理想客户画像，研究市场和竞争对手，并定下价值主张、定位和信息。"
    }
   },
   {
    "n": {
     "en": "Campaign planning",
     "zh": "活动规划"
    },
    "d": {
     "en": "Owned by growth or demand generation. Write the growth plan and master campaign brief, fix goals, funnel stages and KPIs, split the plan by channel, and set budgets and timelines.",
     "zh": "由增长或需求生成团队负责。写增长计划和 master campaign brief，定下目标、漏斗阶段和 KPI，按渠道拆分计划，并确定预算和时间线。"
    }
   },
   {
    "n": {
     "en": "Content",
     "zh": "内容"
    },
    "d": {
     "en": "The content team plans the editorial calendar and produces articles and gated assets like reports. Creative and channel owners make email, landing pages, social copy and sales materials.",
     "zh": "内容团队规划内容日历，产出文章和报告等需要留资下载的素材。创意团队和渠道负责人制作邮件、落地页、社媒文案和销售资料。"
    }
   },
   {
    "n": {
     "en": "Paid media execution",
     "zh": "付费媒体执行"
    },
    "d": {
     "en": "After budgets are split, each paid media owner runs their channel and decides the strategy, keywords and bidding.",
     "zh": "预算分好之后，每个付费媒体负责人运营自己的渠道，决定策略、关键词和出价。"
    }
   },
   {
    "n": {
     "en": "Measurement",
     "zh": "衡量"
    },
    "d": {
     "en": "One source-of-truth data table, channel and campaign reporting, funnel and pipeline analysis, data checks, and an insights deck for leadership.",
     "zh": "统一的数据源表、渠道和活动报告、漏斗和销售管道分析、数据核对，以及给领导看的洞察汇报。"
    }
   },
   {
    "n": {
     "en": "Optimization",
     "zh": "优化"
    },
    "d": {
     "en": "Find what's underperforming, recommend budget changes, track experiments, and record every decision and lesson for the next campaign.",
     "zh": "找出表现不好的地方，建议调整预算，追踪实验，并把每个决定和经验记录下来，留给下一个活动。"
    }
   }
  ]
 },
 "abm-steps": {
  "kind": "journey",
  "play": {
   "en": "Play",
   "zh": "播放"
  },
  "pause": {
   "en": "Pause",
   "zh": "暂停"
  },
  "miss": {
   "en": "If this step is skipped:",
   "zh": "如果跳过这一步："
  },
  "title": {
   "en": "ABM, step by step",
   "zh": "账户营销（ABM）一步一步来"
  },
  "steps": [
   {
    "n": {
     "en": "Pick target accounts",
     "zh": "选定目标账户"
    },
    "d": {
     "en": "Sales and marketing build the Target Account List together from companies that fit your ideal customer profile, and keep it in Salesforce.",
     "zh": "销售和营销一起，从符合理想客户画像的公司里建立目标账户名单，并放进 Salesforce。"
    }
   },
   {
    "n": {
     "en": "Reach the right people",
     "zh": "触达对的人"
    },
    "d": {
     "en": "Upload the list to LinkedIn and serve ads to people at those companies. Layer channels, for example Meta ads to retarget visitors from target companies.",
     "zh": "把名单上传到 LinkedIn，把广告投给这些公司里的人。还可以叠加渠道，比如用 Meta 广告 retarget 来自目标公司的网站访客。"
    }
   },
   {
    "n": {
     "en": "Spot who's showing intent",
     "zh": "找出有购买意向的账户"
    },
    "d": {
     "en": "Intent data platforms such as 6sense, Demandbase and Terminus surface accounts researching your category, so SDRs and paid media can focus on them.",
     "zh": "6sense、Demandbase、Terminus 这类意向数据平台，会找出正在研究你所在品类的账户，让 SDR 和付费媒体可以重点关注。"
    }
   },
   {
    "n": {
     "en": "Coordinate the outreach",
     "zh": "协调触达"
    },
    "d": {
     "en": "SDR and sales outreach lines up with the ads, so a prospect isn't getting a cold call the same week as a cold ad. Direct mail and content syndication can add to it.",
     "zh": "SDR 和销售的触达要和广告配合，避免对方在同一周既被冷呼又看到毫无背景的冷广告。直邮和 content syndication 也可以补充。"
    }
   },
   {
    "n": {
     "en": "Measure penetration",
     "zh": "衡量渗透程度"
    },
    "d": {
     "en": "Count how many target companies engaged, met with sales or became an active opportunity, and track deal velocity and win rate within the list.",
     "zh": "统计有多少目标公司互动过、和销售见过面或变成了真实的商机，并追踪这份名单里的成交速度和赢单率。"
    }
   }
  ]
 },
 "credit-chain": {
  "kind": "journey",
  "play": {
   "en": "Play",
   "zh": "播放"
  },
  "pause": {
   "en": "Pause",
   "zh": "暂停"
  },
  "miss": {
   "en": "If this step is skipped:",
   "zh": "如果跳过这一步："
  },
  "title": {
   "en": "Follow the credit: how a campaign earns credit for a deal in Salesforce",
   "zh": "跟着功劳走：在 Salesforce 里，一个活动是怎么拿到一笔订单的功劳的"
  },
  "steps": [
   {
    "n": {
     "en": "Lead captured with its source",
     "zh": "带着来源的 Lead 被记录"
    },
    "d": {
     "en": "A prospect fills in a form. The Lead keeps its Lead Source and UTM tracking tags, copied in by a hidden form field.",
     "zh": "潜在客户填写表单。Lead 保留了 Lead Source 和 UTM 追踪参数，由表单里的隐藏字段复制进来。"
    },
    "m": {
     "en": "Without the Lead record, the source and UTMs are gone. You can't tell which ad or channel the person came from.",
     "zh": "没有 Lead 记录，来源和 UTM 就丢了，你分不清这个人从哪个广告、哪个渠道来的。"
    }
   },
   {
    "n": {
     "en": "Added to the Campaign",
     "zh": "加入 Campaign"
    },
    "d": {
     "en": "People who attend or click become Campaign Members of the Salesforce Campaign.",
     "zh": "参加或点击的人，成为 Salesforce Campaign 的 Campaign Member。"
    },
    "m": {
     "en": "Salesforce can't tell the person ever touched your campaign.",
     "zh": "Salesforce 不知道这个人接触过你的活动。"
    }
   },
   {
    "n": {
     "en": "Converted to a Contact",
     "zh": "转化成 Contact"
    },
    "d": {
     "en": "When the Lead qualifies, the SDR or sales team converts it into a Contact on the right Account and creates the Opportunity in the same Convert step. The Opportunity can then trace back to the Lead Source and the campaign (UTM) details, once your admin maps those fields.",
     "zh": "Lead 合格之后，SDR 或销售团队把它转化成属于正确 Account 的 Contact，并在同一步 Convert 里创建 Opportunity。这样 Opportunity 就能一路追溯到 Lead 的来源和活动（UTM）信息，前提是 Admin 已经把这些字段映射过去。"
    },
    "m": {
     "en": "The person isn't tied to an Account, and nothing links them to a deal.",
     "zh": "这个人没有归到某个 Account，也没有东西能把他和订单连起来。"
    }
   },
   {
    "n": {
     "en": "Contact Role on the Opportunity",
     "zh": "Opportunity 上的 Contact Role"
    },
    "d": {
     "en": "The converted Contact is usually added to the Opportunity automatically. Sales adds the other people with roles: Decision Maker, Influencer or Technical Buyer.",
     "zh": "转化出来的 Contact 通常会自动加到 Opportunity 上。销售再把其他相关的人加进来并设置角色：Decision Maker、Influencer 或 Technical Buyer。"
    },
    "m": {
     "en": "The campaign touch exists, but it can't reach the deal.",
     "zh": "活动接触是有的，但碰不到那笔订单。"
    }
   },
   {
    "n": {
     "en": "Campaign Influence report",
     "zh": "Campaign Influence 报表"
    },
    "d": {
     "en": "The report shows which campaigns touched the people on the deal and gives each its share of the credit.",
     "zh": "报表显示哪些活动接触过这笔订单里的人，并给每个活动分配功劳。"
    },
    "m": {
     "en": "The data exists, but nobody can show leadership the answer.",
     "zh": "数据虽然在，但没人能把答案拿给领导看。"
    }
   }
  ]
 },
 "funnel": {
  "kind": "funnel",
  "title": {
   "en": "Where each channel fits in the funnel",
   "zh": "每个渠道在漏斗里的位置"
  },
  "pick": {
   "en": "Click a channel to see where it fits",
   "zh": "点击一个渠道，看看它适合漏斗的哪个位置"
  },
  "formats": {
   "en": "Content that fits this channel",
   "zh": "适合这个渠道的内容"
  },
  "tiers": [
   {
    "n": {
     "en": "Top of funnel",
     "zh": "漏斗顶部"
    },
    "d": {
     "en": "The buyer isn't looking for a solution yet. You're building awareness.",
     "zh": "买家还没开始找解决方案，你在建立认知。"
    }
   },
   {
    "n": {
     "en": "Middle of funnel",
     "zh": "漏斗中部"
    },
    "d": {
     "en": "The buyer is researching and comparing.",
     "zh": "买家在研究和比较。"
    }
   },
   {
    "n": {
     "en": "Bottom of funnel",
     "zh": "漏斗底部"
    },
    "d": {
     "en": "The buyer is close to deciding.",
     "zh": "买家接近做决定。"
    }
   }
  ],
  "channels": [
   {
    "n": {
     "en": "LinkedIn Ads",
     "zh": "LinkedIn Ads"
    },
    "t": [
     0,
     1
    ],
    "d": {
     "en": "Targets by job title, company, industry and size. Fits the top and middle of the funnel.",
     "zh": "可按职位、公司、行业和规模定向，适合漏斗顶部和中部。"
    },
    "f": {
     "en": "Product videos, blog posts, whitepapers and reports.",
     "zh": "产品视频、博客文章、白皮书和报告。"
    }
   },
   {
    "n": {
     "en": "Google Search Ads",
     "zh": "Google 搜索广告"
    },
    "t": [
     1,
     2
    ],
    "d": {
     "en": "Works on keywords and search intent. Fits the middle and bottom of the funnel.",
     "zh": "基于关键词和搜索意图，适合漏斗中部和底部。"
    },
    "f": {
     "en": "Reports, whitepapers, buyer's guides, product pages and demo pages.",
     "zh": "报告、白皮书、买家指南、产品页和演示页。"
    }
   },
   {
    "n": {
     "en": "Association webinars",
     "zh": "行业协会 webinar"
    },
    "t": [
     0,
     1
    ],
    "d": {
     "en": "Borrows an industry association's credibility to reach people you can't reach alone. Fits the top to middle.",
     "zh": "借行业协会的信任背书，触达你自己触达不到的人，适合漏斗顶部到中部。"
    },
    "f": {
     "en": "Thought leadership webinars that build credibility and bring in new leads.",
     "zh": "建立信誉、并带来新线索的思想领导力类 webinar。"
    }
   },
   {
    "n": {
     "en": "Organic search and blog",
     "zh": "自然搜索和博客"
    },
    "t": [
     0,
     1
    ],
    "d": {
     "en": "Content that ranks for the questions buyers ask. Builds awareness and feeds early research.",
     "zh": "针对买家会搜的问题做内容并获得排名，建立认知，也支撑早期研究。"
    },
    "f": {
     "en": "Blog posts, how-to guides, comparison pages and glossaries.",
     "zh": "博客文章、操作指南、对比页面和术语表。"
    }
   },
   {
    "n": {
     "en": "Content syndication",
     "zh": "内容分发"
    },
    "t": [
     0,
     1
    ],
    "d": {
     "en": "Partners promote your gated content to their audience. Fits the top and middle.",
     "zh": "合作方把你的门槛内容推给他们的受众，适合漏斗顶部和中部。"
    },
    "f": {
     "en": "Gated whitepapers, reports and eBooks.",
     "zh": "需要留资料下载的白皮书、报告和电子书。"
    }
   },
   {
    "n": {
     "en": "Events and trade shows",
     "zh": "活动和展会"
    },
    "t": [
     1
    ],
    "d": {
     "en": "Face-to-face time with buyers who are already researching. Fits the middle.",
     "zh": "和已经在研究的买家面对面交流，适合漏斗中部。"
    },
    "f": {
     "en": "Booth demos, speaking sessions, customer panels and follow-up emails.",
     "zh": "展位演示、演讲、客户圆桌和会后跟进邮件。"
    }
   },
   {
    "n": {
     "en": "Email nurture",
     "zh": "邮件培育"
    },
    "t": [
     1,
     2
    ],
    "d": {
     "en": "Email is a powerful nurture engine, not a broadcast tool. Most buyers don't convert the first time they meet you, so you attract them first, then move them through nurture sequences. Fits the middle and bottom.",
     "zh": "邮件是很强的培育引擎，不是群发工具。大多数买家第一次接触你时不会转化，所以先吸引他们，再用邮件培育序列一步步推进。适合漏斗中部和底部。"
    },
    "f": {
     "en": "Nurture series, case studies, product updates, webinar invitations and demo offers.",
     "zh": "培育邮件序列、案例研究、产品更新、webinar 邀请和演示邀约。"
    }
   },
   {
    "n": {
     "en": "Retargeting (Meta, display, LinkedIn)",
     "zh": "再营销（Meta、展示广告、LinkedIn）"
    },
    "t": [
     1,
     2
    ],
    "d": {
     "en": "Brings back people who already visited your site. Fits the middle and bottom.",
     "zh": "把已经访问过你网站的人再次触达，适合漏斗中部和底部。"
    },
    "f": {
     "en": "Customer stories, case studies, product comparisons and demo or trial offers.",
     "zh": "客户故事、案例研究、产品对比，以及演示或试用邀约。"
    }
   },
   {
    "n": {
     "en": "Direct mail (ABM)",
     "zh": "直邮（ABM）"
    },
    "t": [
     1,
     2
    ],
    "d": {
     "en": "Physical touches for a short list of target accounts. Fits the middle and bottom.",
     "zh": "对一小批目标客户做实体触达，适合漏斗中部和底部。"
    },
    "f": {
     "en": "Personalised letters, account-specific one-pagers and executive invitations.",
     "zh": "个性化信件、针对客户定制的一页纸和高管邀请函。"
    }
   }
  ]
 },
 "stages": {
  "kind": "stages",
  "title": {
   "en": "Content by funnel stage: click a stage",
   "zh": "按漏斗阶段看内容：点击一个阶段"
  },
  "labels": {
   "mind": {
    "en": "What the buyer is thinking",
    "zh": "买家在想什么"
   },
   "goal": {
    "en": "Goal",
    "zh": "目标"
   },
   "types": {
    "en": "Content types",
    "zh": "内容类型"
   },
   "measure": {
    "en": "What to measure",
    "zh": "衡量什么"
   },
   "cta": {
    "en": "Typical call to action",
    "zh": "典型行动号召"
   }
  },
  "stages": [
   {
    "s": "TOFU",
    "n": {
     "en": "Top of funnel (TOFU): awareness",
     "zh": "漏斗顶部（TOFU）：建立认知"
    },
    "mind": {
     "en": "\"I have a problem, but I don't know the solutions yet.\"",
     "zh": "“我有个问题，但还不了解有哪些解决办法。”"
    },
    "goal": {
     "en": "Get found and earn attention. Teach, don't sell.",
     "zh": "被找到并赢得关注。重点是教育，不是推销。"
    },
    "types": [
     {
      "n": {
       "en": "Blog posts and SEO articles",
       "zh": "博客文章和 SEO 文章"
      },
      "d": {
       "en": "Answer the questions buyers search for.",
       "zh": "回答买家会搜索的问题。"
      }
     },
     {
      "n": {
       "en": "Social posts and short videos",
       "zh": "社交媒体帖子和短视频"
      },
      "d": {
       "en": "Quick ideas that build familiarity with your brand.",
       "zh": "用简短的想法让人熟悉你的品牌。"
      }
     },
     {
      "n": {
       "en": "Podcasts and thought leadership",
       "zh": "播客和思想领导力内容"
      },
      "d": {
       "en": "A point of view that builds credibility.",
       "zh": "通过观点建立信誉。"
      }
     },
     {
      "n": {
       "en": "Industry reports and infographics",
       "zh": "行业报告和信息图"
      },
      "d": {
       "en": "Data that is easy to share and cite.",
       "zh": "容易分享和引用的数据。"
      }
     },
     {
      "n": {
       "en": "Educational webinars",
       "zh": "教育类 webinar"
      },
      "d": {
       "en": "Teach a topic, not your product.",
       "zh": "讲一个主题，而不是讲你的产品。"
      }
     }
    ],
    "measure": {
     "en": "Traffic, reach, new followers and subscribers.",
     "zh": "流量、触达、新增关注者和订阅者。"
    },
    "cta": {
     "en": "Read more, subscribe, follow.",
     "zh": "继续阅读、订阅、关注。"
    }
   },
   {
    "s": "MOFU",
    "n": {
     "en": "Middle of funnel (MOFU): consideration",
     "zh": "漏斗中部（MOFU）：考虑比较"
    },
    "mind": {
     "en": "\"I'm researching options and comparing them.\"",
     "zh": "“我在研究各种方案，并做比较。”"
    },
    "goal": {
     "en": "Earn trust and show you understand the problem. Capture the lead.",
     "zh": "赢得信任，表明你懂这个问题，并留下线索。"
    },
    "types": [
     {
      "n": {
       "en": "Whitepapers and eBooks",
       "zh": "白皮书和电子书"
      },
      "d": {
       "en": "In-depth answers worth an email address.",
       "zh": "值得对方留下邮箱的深度内容。"
      }
     },
     {
      "n": {
       "en": "How-to guides, checklists and templates",
       "zh": "操作指南、清单和模板"
      },
      "d": {
       "en": "Practical tools people use right away.",
       "zh": "对方马上就能用上的实用工具。"
      }
     },
     {
      "n": {
       "en": "Webinars and workshops",
       "zh": "webinar 和工作坊"
      },
      "d": {
       "en": "Live teaching with questions answered.",
       "zh": "现场讲解并回答问题。"
      }
     },
     {
      "n": {
       "en": "Comparison and buyer's guides",
       "zh": "对比指南和买家指南"
      },
      "d": {
       "en": "Help the buyer judge the options.",
       "zh": "帮助买家评估不同选择。"
      }
     },
     {
      "n": {
       "en": "Analyst reports and email nurture series",
       "zh": "分析师报告和邮件培育序列"
      },
      "d": {
       "en": "Third-party proof, then regular follow-up.",
       "zh": "第三方的背书，加上持续的跟进。"
      }
     }
    ],
    "measure": {
     "en": "Downloads, leads, MQLs and email engagement.",
     "zh": "下载量、线索、MQL 和邮件互动。"
    },
    "cta": {
     "en": "Download, register, subscribe to the series.",
     "zh": "下载、报名、订阅系列邮件。"
    }
   },
   {
    "s": "BOFU",
    "n": {
     "en": "Bottom of funnel (BOFU): decision",
     "zh": "漏斗底部（BOFU）：做决定"
    },
    "mind": {
     "en": "\"I'm close to choosing. Can this company deliver?\"",
     "zh": "“我快要做选择了。这家公司能做到吗？”"
    },
    "goal": {
     "en": "Prove you can deliver and make the next step easy.",
     "zh": "证明你能做到，并让下一步变得容易。"
    },
    "types": [
     {
      "n": {
       "en": "Case studies and customer stories",
       "zh": "案例研究和客户故事"
      },
      "d": {
       "en": "Real results from a company like theirs.",
       "zh": "和对方类似的公司取得的真实结果。"
      }
     },
     {
      "n": {
       "en": "Product demos and free trials",
       "zh": "产品演示和免费试用"
      },
      "d": {
       "en": "Let them see and try it.",
       "zh": "让对方亲眼看到、亲手试用。"
      }
     },
     {
      "n": {
       "en": "ROI calculators and business cases",
       "zh": "ROI 计算器和商业论证"
      },
      "d": {
       "en": "Help the buyer justify the purchase internally.",
       "zh": "帮买家在公司内部说明为什么要买。"
      }
     },
     {
      "n": {
       "en": "Pricing and product comparison pages",
       "zh": "价格页和产品对比页"
      },
      "d": {
       "en": "Answer the last practical questions.",
       "zh": "回答最后的实际问题。"
      }
     },
     {
      "n": {
       "en": "Testimonials and reference calls",
       "zh": "客户评价和客户引荐通话"
      },
      "d": {
       "en": "Another customer vouches for you.",
       "zh": "由另一位客户为你背书。"
      }
     }
    ],
    "measure": {
     "en": "Demo requests, opportunities and win rate.",
     "zh": "演示申请、商机和赢单率。"
    },
    "cta": {
     "en": "Book a demo, start a trial, talk to sales.",
     "zh": "预约演示、开始试用、联系销售。"
    }
   }
  ]
 },
 "content-match": {
  "kind": "match",
  "title": {
   "en": "Which stage does each piece of content fit? Match them",
   "zh": "每份内容适合哪个阶段？把它们对应起来"
  },
  "teams": {
   "en": [
    "TOFU (awareness)",
    "MOFU (consideration)",
    "BOFU (decision)"
   ],
   "zh": [
    "TOFU（认知）",
    "MOFU（考虑）",
    "BOFU（决策）"
   ]
  },
  "tasks": [
   {
    "t": {
     "en": "A blog post answering a common industry question",
     "zh": "一篇回答常见行业问题的博客文章"
    },
    "a": 0,
    "e": {
     "en": "It teaches and attracts people who are still learning about the problem.",
     "zh": "它教育并吸引还在了解这个问题的人。"
    }
   },
   {
    "t": {
     "en": "A whitepaper that readers download with their email",
     "zh": "读者留下邮箱才能下载的白皮书"
    },
    "a": 1,
    "e": {
     "en": "Detailed content worth an email address belongs in the middle.",
     "zh": "值得留下邮箱的详细内容属于中部。"
    }
   },
   {
    "t": {
     "en": "A customer case study with real results",
     "zh": "一份有真实成果的客户案例研究"
    },
    "a": 2,
    "e": {
     "en": "It proves you can deliver, which helps a buyer who is close to deciding.",
     "zh": "它证明你能做到，对快要做决定的买家有帮助。"
    }
   },
   {
    "t": {
     "en": "A short LinkedIn video about an industry trend",
     "zh": "一条关于行业趋势的 LinkedIn 短视频"
    },
    "a": 0,
    "e": {
     "en": "Short, shareable content builds awareness at the top.",
     "zh": "简短、容易分享的内容负责顶部的认知。"
    }
   },
   {
    "t": {
     "en": "An email nurture series that follows up after a download",
     "zh": "下载后持续跟进的邮件培育序列"
    },
    "a": 1,
    "e": {
     "en": "Nurture emails keep a researching buyer engaged in the middle of the funnel.",
     "zh": "培育邮件让还在研究的买家在漏斗中部保持互动。"
    }
   },
   {
    "t": {
     "en": "A free trial or a demo request page",
     "zh": "免费试用或演示申请页"
    },
    "a": 2,
    "e": {
     "en": "It makes the next step easy for someone ready to decide.",
     "zh": "它让准备做决定的人更容易迈出下一步。"
    }
   }
  ],
  "right": {
   "en": "Right",
   "zh": "答对了"
  },
  "wrong": {
   "en": "Not quite",
   "zh": "不太对"
  },
  "score": {
   "en": "You matched",
   "zh": "你答对了"
  },
  "of": {
   "en": "of",
   "zh": "/"
  },
  "reset": {
   "en": "Try again",
   "zh": "重新来"
  }
 },
 "abm-vs-leadgen": {
  "kind": "compare",
  "title": {
   "en": "Traditional lead generation vs. account-based marketing",
   "zh": "传统线索获取 vs. 账户营销"
  },
  "cols": [
   {
    "en": "Lead generation",
    "zh": "线索获取"
   },
   {
    "en": "Account-based marketing",
    "zh": "账户营销"
   }
  ],
  "rows": [
   {
    "l": {
     "en": "Starting point",
     "zh": "起点"
    },
    "a": {
     "en": "A broad audience",
     "zh": "一个广泛的受众"
    },
    "b": {
     "en": "A list of named target accounts",
     "zh": "一份指名的目标账户名单"
    }
   },
   {
    "l": {
     "en": "Who you reach",
     "zh": "触达谁"
    },
    "a": {
     "en": "Individuals who respond",
     "zh": "主动响应的个人"
    },
    "b": {
     "en": "The buying group inside each account",
     "zh": "每个账户里的买家小组"
    }
   },
   {
    "l": {
     "en": "Content",
     "zh": "内容"
    },
    "a": {
     "en": "The same for everyone",
     "zh": "对所有人都一样"
    },
    "b": {
     "en": "Tailored to the account or industry",
     "zh": "按账户或行业定制"
    }
   },
   {
    "l": {
     "en": "Channels",
     "zh": "渠道"
    },
    "a": {
     "en": "Search, social, email blasts, content downloads",
     "zh": "搜索、社交、群发邮件、内容下载"
    },
    "b": {
     "en": "Account-targeted ads, intent data, SDR outreach, direct mail, executive events",
     "zh": "针对账户的广告、意向数据、SDR 触达、直邮、高管活动"
    }
   },
   {
    "l": {
     "en": "Sales and marketing",
     "zh": "销售和营销"
    },
    "a": {
     "en": "Marketing passes leads to sales",
     "zh": "营销把线索交给销售"
    },
    "b": {
     "en": "Both work the same list together",
     "zh": "双方一起经营同一份名单"
    }
   },
   {
    "l": {
     "en": "Success looks like",
     "zh": "成功的样子"
    },
    "a": {
     "en": "Leads, MQLs and cost per lead",
     "zh": "线索数、MQL 和每条线索成本"
    },
    "b": {
     "en": "Accounts engaged, pipeline and win rate from the list",
     "zh": "名单上互动的账户数、销售管道和赢单率"
    }
   },
   {
    "l": {
     "en": "Best fit",
     "zh": "最适合"
    },
    "a": {
     "en": "Many buyers and lower deal sizes",
     "zh": "买家多、单价较低"
    },
    "b": {
     "en": "Large deals, long cycles and a limited set of buyers",
     "zh": "大单、周期长、买家范围有限"
    }
   }
  ]
 },
 "abm-tools": {
  "kind": "match",
  "title": {
   "en": "Which ABM tool does which job? Match them",
   "zh": "哪个 ABM 工具负责哪项工作？把它们对应起来"
  },
  "teams": {
   "en": [
    "Build the account list",
    "Spot intent",
    "Reach the accounts",
    "Work the accounts"
   ],
   "zh": [
    "建立账户名单",
    "发现购买意向",
    "触达账户",
    "跟进账户"
   ]
  },
  "tasks": [
   {
    "t": {
     "en": "ZoomInfo or Clay company and contact data",
     "zh": "ZoomInfo 或 Clay 的公司和联系人数据"
    },
    "a": 0,
    "e": {
     "en": "Data tools help you build and enrich the Target Account List.",
     "zh": "数据工具帮你建立并补全目标账户名单。"
    }
   },
   {
    "t": {
     "en": "6sense, Demandbase or Bombora",
     "zh": "6sense、Demandbase 或 Bombora"
    },
    "a": 1,
    "e": {
     "en": "Intent platforms show which accounts are researching your category.",
     "zh": "意向平台会显示哪些账户正在研究你的品类。"
    }
   },
   {
    "t": {
     "en": "LinkedIn account targeting or Google Ads customer match",
     "zh": "LinkedIn 账户定向或 Google Ads 客户匹配"
    },
    "a": 2,
    "e": {
     "en": "You upload the list and show ads to people at those companies.",
     "zh": "上传名单，把广告投给这些公司里的人。"
    }
   },
   {
    "t": {
     "en": "Direct mail and gifting to key contacts",
     "zh": "给关键联系人寄直邮和礼品"
    },
    "a": 2,
    "e": {
     "en": "Direct mail is another way to reach people at target accounts.",
     "zh": "直邮是触达目标账户中人员的另一种方式。"
    }
   },
   {
    "t": {
     "en": "SDRs calling and emailing the buying group",
     "zh": "SDR 给买家小组打电话、发邮件"
    },
    "a": 3,
    "e": {
     "en": "Outreach lines up with the ads so the buyer gets a coordinated experience.",
     "zh": "触达要和广告配合，让买家得到协调一致的体验。"
    }
   },
   {
    "t": {
     "en": "Salesforce showing which target accounts engaged",
     "zh": "Salesforce 显示哪些目标账户有互动"
    },
    "a": 3,
    "e": {
     "en": "The CRM is where sales and marketing track and work the accounts together.",
     "zh": "CRM 是销售和营销一起追踪、经营这些账户的地方。"
    }
   }
  ],
  "right": {
   "en": "Right",
   "zh": "答对了"
  },
  "wrong": {
   "en": "Not quite",
   "zh": "不太对"
  },
  "score": {
   "en": "You matched",
   "zh": "你答对了"
  },
  "of": {
   "en": "of",
   "zh": "/"
  },
  "reset": {
   "en": "Try again",
   "zh": "重新来"
  }
 }
}
''')
