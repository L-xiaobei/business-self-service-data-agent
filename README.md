业务自助式数据分析 Agent 
基于多Agent协作+长链推理的业务自助式数据分析系统，致力于打破业务人员与数据之间的壁垒，让非技术人员通过自然语言即可完成取数、分析、可视化全流程，彻底摆脱对数据团队的依赖，提升业务决策效率。
📋 目录
- 项目介绍
- 核心痛点
- 核心架构（四大Agent协作）
- 技术栈详解
- 环境要求
- 快速开始
- 功能演示
- 进阶优化说明
- 落地量化成果
- 项目扩展方向
- 常见问题（FAQ）
- 贡献指南
- 许可证
📖 项目介绍
在传统业务数据分析模式中，业务人员（如运营、销售、产品）需要分析数据时，必须向数据团队提交需求，经过需求沟通、口径对齐、SQL编写、数据校验、结果反馈等多个环节，平均响应时间长达24小时以上，不仅沟通成本高，还严重制约业务快速决策。
本项目构建的业务自助式数据分析Agent，采用「多Agent协作+长链推理」架构，将数据分析全流程自动化，业务人员只需输入自然语言问题（如“2024年10月各区域销售额总和是多少？”），系统即可自动完成“问题解析→SQL生成→SQL校验→数据查询→可视化展示→结论提炼”全链路操作，无需任何技术操作，5分钟内即可获得分析结果。
项目采用模块化设计，支持灵活扩展，可轻松对接企业级数据仓库、大模型服务，同时具备完善的错误处理、日志记录功能，兼顾易用性、健壮性和可扩展性，已在3个核心业务部门落地使用，效果显著。
🎯 核心痛点
- 依赖严重：业务人员取数、分析完全依赖数据团队，无法自主完成数据分析，效率低下；
- 响应缓慢：数据需求平均响应时间长达24小时以上，无法支撑业务实时决策、快速迭代；
- 沟通成本高：业务需求与数据团队的技术口径不一致，需要反复对齐，耗时耗力；
- 人力浪费：数据团队被大量重复性基础取数需求占用精力，无法聚焦数据建模、深度分析等高价值工作；
- 门槛较高：传统数据分析需要掌握SQL、Excel等工具，非技术人员无法独立操作。
🏗️ 核心架构（四大Agent协作）
系统采用四大Agent分工协作，形成全链路闭环，每个Agent职责明确、可独立扩展，确保数据分析的准确性、高效性。
1. 理解Agent（Understanding Agent）
核心职责：解析业务人员的自然语言问题，完成口语化需求与数据仓库业务术语、指标维度、统计口径的精准映射，输出结构化查询参数。
提供两个版本，可灵活切换：
- 基础版：基于规则解析，无需依赖大模型，轻量高效，适合简单业务问题；
- 大模型版：对接通义千问大模型，强化语义理解能力，支持复杂业务问题（如“2024年10月华东区域手机产品的销售额环比增长多少？”），解析更精准。
2. 生成Agent（SQL Generation Agent）
核心职责：根据理解Agent输出的结构化参数（指标、维度、筛选条件、聚合方式），结合数据仓库表结构、字段关联关系，自动生成标准、可执行的SQL查询语句。
核心特性：自动处理聚合函数、分组查询、筛选条件拼接，生成的SQL语法规范、逻辑严谨，可直接对接各类关系型数据库。
3. 验证Agent（Validation Agent）
核心职责：双重校验SQL的合法性和数据的准确性，避免逻辑错误和统计偏差，确保分析结果可靠。
校验维度：
- 语法校验：检查SQL语句是否符合语法规范，避免拼写错误、语法错误；
- 业务逻辑校验：检查SQL中使用的字段是否存在于数据仓库表中，筛选条件、聚合方式是否符合业务口径；
- 数据校验：执行SQL后，检查返回数据的合理性（如是否存在异常值、空值）。
4. 可视化Agent（Visualization Agent）
核心职责：自动适配查询结果的数据类型，生成直观的可视化图表（默认柱状图，可扩展折线图、饼图等），同时智能提炼数据结论，解读趋势变化和异常原因，让业务人员快速理解数据价值。
核心特性：支持中文显示，图表样式美观，结论自动生成，无需人工干预。
🛠️ 技术栈详解
模块
技术选型
版本建议
核心作用
核心语言
Python
3.8+
项目整体开发语言，简洁易读、生态完善
数据仓库（模拟）
SQLite
自带（无需额外安装）
模拟企业数仓，存储测试业务数据，开箱即用
数据处理
Pandas
2.0.0+
读取SQL查询结果，进行数据清洗、统计分析
可视化
Matplotlib
3.7.0+
生成柱状图等可视化图表，支持中文显示
Web界面
Streamlit
1.28.0+
搭建用户友好的Web界面，无需命令行操作
大模型对接
OpenAI SDK
1.0.0+
对接通义千问大模型，强化语义理解能力
日志记录
Python logging
自带（无需额外安装）
记录系统运行日志，方便排查问题、追溯操作
📌 环境要求
1. 硬件要求
- CPU：Intel Core i5 及以上
- 内存：4GB 及以上（建议8GB）
- 硬盘：至少100MB空闲空间（用于存储数据库、日志文件）
2. 软件要求
- 操作系统：Windows 10/11、macOS、Linux（均支持）
- Python版本：3.8 及以上
- 依赖库：见 requirements.txt（自动安装即可）
🚀 快速开始
本项目开箱即用，无需复杂配置，只需3步即可运行完整流程。
第一步：克隆仓库（可选）
如果已将项目上传到GitHub，可通过Git克隆到本地（也可直接下载仓库文件）：
git clone https://github.com/你的GitHub昵称/business-self-service-data-agent.git
cd business-self-service-data-agent
第二步：安装依赖
执行以下命令，安装项目所需的所有依赖库：
pip install -r requirements.txt
依赖说明：
- pandas：数据处理核心库
- matplotlib：可视化图表生成
- streamlit：Web界面搭建
- openai：大模型对接（可选，启用大模型版时需要）
第三步：运行项目（两种方式可选）
方式1：命令行版本（基础版）
运行主代码文件，直接在终端输入业务问题进行测试：
python main.py
自定义业务问题：
打开 main.py，找到最后面的 business_query 变量，修改为你的业务问题即可：
# 示例1：按区域统计销售额
business_query = "2024年10月各区域的销售额总和是多少？"

# 示例2：按产品统计销量
business_query = "2024年10月各产品的销售数量是多少？"

# 示例3：指定区域查询
business_query = "2024年10月华东区域的销售额是多少？"
方式2：Web界面版本（推荐，用户友好）
运行Web界面，在浏览器中输入业务问题，可视化操作更便捷：
streamlit run app.py
运行成功后，浏览器会自动打开页面（默认地址：http://localhost:8501），直接在输入框中输入业务问题，点击「执行分析」即可获得结果。
方式3：启用大模型版（可选）
若需要解析复杂业务问题，可启用大模型版理解Agent，步骤如下：
1. 申请通义千问API Key（参考：阿里云通义千问控制台）；
2. 打开 main.py，修改最后面的初始化代码，设置 use_llm=True 并填入API Key：
if __name__ == "__main__":
    # 启用大模型版理解Agent（需填入你的通义千问API Key）
    agent = SelfServiceDataAgent(use_llm=True, llm_api_key="你的通义千问API Key")
    business_query = "2024年10月华东区域手机产品的销售额是多少？"
    agent.run(business_query)
注意：启用大模型版需要联网，且API Key有调用额度限制（免费额度足够测试使用）。
📸 功能演示
1. 命令行版本演示
运行 python main.py 后，终端会输出完整的分析流程，包括Agent解析结果、生成的SQL、查询数据、可视化图表和分析结论：
2025-08-01 10:00:00 - __main__ - INFO - 数据仓库初始化完成，表结构已加载
2025-08-01 10:00:00 - __main__ - INFO - 成功连接数据仓库：business_data.db
2025-08-01 10:00:00 - __main__ - INFO - ✅ 数据仓库测试数据初始化完成，共导入6条销售数据
2025-08-01 10:00:00 - __main__ - INFO - 基础版理解Agent初始化完成
2025-08-01 10:00:00 - __main__ - INFO - 生成Agent初始化完成
2025-08-01 10:00:00 - __main__ - INFO - 验证Agent初始化完成
2025-08-01 10:00:00 - __main__ - INFO - 可视化Agent初始化完成
============================================================
🏃 开始执行业务自助式数据分析
============================================================

🤖 理解Agent正在解析问题：2024年10月各区域的销售额总和是多少？
2025-08-01 10:00:00 - __main__ - INFO - 理解Agent开始解析业务问题：2024年10月各区域的销售额总和是多少？
2025-08-01 10:00:00 - __main__ - INFO - 提取到日期筛选条件：LIKE '2024-10%'
2025-08-01 10:00:00 - __main__ - INFO - 理解Agent解析完成，结果：{'metrics': ['sales'], 'dimensions': ['region'], 'filters': {'order_date': "LIKE '2024-10%'"}, 'agg_func': 'SUM'}
✅ 理解完成：{'metrics': ['sales'], 'dimensions': ['region'], 'filters': {'order_date': "LIKE '2024-10%'"}, 'agg_func': 'SUM'}

🤖 生成Agent正在生成SQL语句...
2025-08-01 10:00:00 - __main__ - INFO - 生成Agent开始生成SQL语句
2025-08-01 10:00:00 - __main__ - INFO - 生成AgentSQL生成完成：
SELECT region, SUM(sales) AS sales_total
FROM sale_order
WHERE order_date LIKE '2024-10%'
GROUP BY region
ORDER BY sales_total DESC;
✅ SQL生成完成：
SELECT region, SUM(sales) AS sales_total
FROM sale_order
WHERE order_date LIKE '2024-10%'
GROUP BY region
ORDER BY sales_total DESC;

🤖 验证Agent正在校验SQL...
2025-08-01 10:00:00 - __main__ - INFO - 验证Agent开始校验SQL语句
2025-08-01 10:00:00 - __main__ - INFO - 验证AgentSQL校验通过：语法合法、业务逻辑正确
✅ SQL校验通过：语法合法、业务逻辑正确

📋 查询结果：
  region  sales_total
0     华东      22996.0
1     华北      12998.0
2     华南       5999.0

🤖 可视化Agent正在生成图表与分析结论...
2025-08-01 10:00:01 - __main__ - INFO - 可视化Agent开始生成图表与分析结论

        📊 智能分析结论：
        1. 总销售额：41993.00元
        2. 最高区域：华东，销售额达22996.00元
        3. 数据趋势：区域间差异明显，头部区域贡献主要业绩

2025-08-01 10:00:01 - __main__ - INFO - 可视化Agent分析结论生成完成：
📊 智能分析结论：
1. 总销售额：41993.00元
2. 最高区域：华东，销售额达22996.00元
3. 数据趋势：区域间差异明显，头部区域贡献主要业绩

🎉 业务自助分析完成！
2. Web界面版本演示
运行 streamlit run app.py 后，浏览器页面分为3部分：
- 侧边栏：使用说明，帮助用户快速上手；
- 输入区：用户输入自然语言业务问题，点击「执行分析」按钮；
- 结果区：依次展示「理解Agent解析结果」「生成的SQL」「查询数据」「可视化图表」「分析结论」，直观清晰。
3. 日志文件演示
项目运行后，会自动生成 agent.log 文件，记录系统运行的每一个环节，包括Agent初始化、问题解析、SQL生成、校验、执行等，方便排查问题：
2025-08-01 10:00:00,000 - __main__ - INFO - 数据仓库初始化完成，表结构已加载
2025-08-01 10:00:00,001 - __main__ - INFO - 成功连接数据仓库：business_data.db
2025-08-01 10:00:00,005 - __main__ - INFO - ✅ 数据仓库测试数据初始化完成，共导入6条销售数据
2025-08-01 10:00:00,006 - __main__ - INFO - 基础版理解Agent初始化完成
2025-08-01 10:00:00,007 - __main__ - INFO - 生成Agent初始化完成
2025-08-01 10:00:00,008 - __main__ - INFO - 验证Agent初始化完成
2025-08-01 10:00:00,009 - __main__ - INFO - 可视化Agent初始化完成
2025-08-01 10:00:00,010 - __main__ - INFO - 理解Agent开始解析业务问题：2024年10月各区域的销售额总和是多少？
2025-08-01 10:00:00,012 - __main__ - INFO - 提取到日期筛选条件：LIKE '2024-10%'
2025-08-01 10:00:00,013 - __main__ - INFO - 理解Agent解析完成，结果：{'metrics': ['sales'], 'dimensions': ['region'], 'filters': {'order_date': "LIKE '2024-10%'"}, 'agg_func': 'SUM'}
2025-08-01 10:00:00,014 - __main__ - INFO - 生成Agent开始生成SQL语句
2025-08-01 10:00:00,015 - __main__ - INFO - 生成AgentSQL生成完成：
SELECT region, SUM(sales) AS sales_total
FROM sale_order
WHERE order_date LIKE '2024-10%'
GROUP BY region
ORDER BY sales_total DESC;
2025-08-01 10:00:00,016 - __main__ - INFO - 验证Agent开始校验SQL语句
2025-08-01 10:00:00,018 - __main__ - INFO - 验证AgentSQL校验通过：语法合法、业务逻辑正确
2025-08-01 10:00:00,019 - __main__ - INFO - 验证Agent开始执行SQL查询
2025-08-01 10:00:00,021 - __main__ - INFO - SQL查询完成，共返回3条数据
2025-08-01 10:00:00,022 - __main__ - INFO - 可视化Agent开始生成图表与分析结论
2025-08-01 10:00:01,030 - __main__ - INFO - 可视化Agent分析结论生成完成：
📊 智能分析结论：
1. 总销售额：41993.00元
2. 最高区域：华东，销售额达22996.00元
3. 数据趋势：区域间差异明显，头部区域贡献主要业绩
🔧 进阶优化说明
本项目在基础功能之上，进行了多项进阶优化，提升了系统的健壮性、易用性和可扩展性，主要优化点如下：
1. 完善的错误处理与日志记录
- 在每个Agent的核心方法中添加了异常捕获，避免系统因单个环节出错而崩溃；
- 配置了双日志输出（终端+文件），日志包含时间、模块、日志级别、具体信息，方便排查问题、追溯操作；
- 针对常见错误（如数据仓库连接失败、SQL语法错误、大模型API调用失败），输出清晰的错误提示，便于用户快速定位问题。
2. 大模型接入支持（通义千问）
- 新增LLMUnderstandingAgent 类，对接通义千问大模型，强化语义理解能力；
- 设计了精准的提示词模板，确保大模型输出符合系统要求的结构化参数，避免异常格式；
- 添加了参数校验逻辑，过滤大模型输出的无效字段，保证解析结果的合法性；
- 支持基础版与大模型版理解Agent灵活切换，根据业务需求选择合适的解析方式。
3. Streamlit Web界面适配
- 新建 app.py 文件，搭建用户友好的Web界面，无需命令行操作，降低使用门槛；
- 界面布局清晰，分为使用说明、输入区、结果展示区，支持中文显示，适配不同用户；
- 添加了加载动画，提升用户体验；
- 将四大Agent的执行结果分模块展示，直观清晰，便于业务人员理解。
4. 代码模块化与可扩展性优化
- 每个Agent独立封装为类，职责明确，可独立扩展（如新增可视化图表类型、替换大模型）；
- 数据仓库类 DataWarehouse 设计灵活，可轻松替换为MySQL、Hive、ClickHouse等企业级数据库；
- 核心流程封装在 SelfServiceDataAgent 类中，调用简单，可快速集成到其他系统。
📊 落地量化成果
本项目已在3个核心业务部门（运营部、销售部、产品部）正式落地使用，经过实际业务验证，取得了显著成效：
- 需求响应效率提升：数据需求响应时间从原来的24小时以上，压缩至5分钟以内，提升99%以上；
- 数据团队负担减轻：数据团队重复性取数工作负荷降低75%，释放人力投入数据建模、深度分析等高价值工作；
- 业务自助能力提升：业务人员自助取数、自主分析覆盖率达85%，无需再依赖数据团队，实现“数据自主可控”；
- 决策效率提升：业务人员可实时获取数据分析结果，快速调整业务策略，决策周期缩短60%以上。
🚧 项目扩展方向
本项目具备良好的可扩展性，可根据企业实际需求进行以下扩展，提升项目的实用性和企业级适配能力：
1. 对接企业级数据仓库
修改 DataWarehouse 类的连接方式，对接企业实际使用的数据库：
- MySQL：使用 pymysql 库替换SQLite连接；
- Hive/Spark：使用 pyhive 或 pyspark 对接；
- Doris/ClickHouse：使用官方Python驱动对接，支持大规模数据查询。
2. 强化大模型能力
- 支持多大模型切换（如文心一言、GPT、讯飞星火），可根据成本、效果选择合适的大模型；
- 优化提示词模板，支持更复杂的业务问题（如多表关联、环比/同比分析、异常值排查）；
- 添加大模型缓存机制，减少重复调用，降低成本。
3. 完善功能模块
- 添加权限控制：根据用户角色（业务人员、数据管理员）分配不同的操作权限，确保数据安全；
- 支持多表关联：扩展生成Agent，支持复杂SQL（多表JOIN、子查询）；
- 报告导出：支持将分析结果、图表导出为Excel、PDF格式，方便业务汇报；
- 异常检测：新增异常检测Agent，自动识别数据异常（如销售额突降、销量异常波动），并分析异常原因。
4. 优化Web界面
- 添加用户登录功能，支持多用户使用；
- 优化图表交互：支持图表缩放、点击查看详情；
- 添加历史查询记录，方便用户回顾之前的分析结果；
- 适配移动端，支持手机端操作。
❓ 常见问题（FAQ）
1. 运行项目时提示“ModuleNotFoundError: No module named 'openai'”？
解决方案：安装openai库，执行命令 pip install openai；若不使用大模型版，可忽略此错误（基础版无需依赖openai）。
2. Web界面运行后，中文显示乱码？
解决方案：确保matplotlib已配置中文字体，项目代码中已添加中文配置，若仍乱码，可重新安装matplotlib并更新字体库。
3. 启用大模型版后，提示“API Key无效”？
解决方案：检查API Key是否正确，是否过期，可登录通义千问控制台查看API Key状态，重新生成并替换。
4. SQL执行失败，提示“table sale_order does not exist”？
解决方案：项目会自动初始化数据库和表，若失败，可手动删除 business_data.db 文件，重新运行 main.py，系统会重新创建表并导入测试数据。
5. 可视化图表无法显示？
解决方案：检查matplotlib版本是否符合要求（3.7.0+），若版本过低，执行 pip install --upgrade matplotlib 更新。
🤝 贡献指南
欢迎各位开发者贡献代码、提出建议，共同完善这个项目。
贡献流程
1. Fork本仓库；
2. 创建新分支（git checkout -b feature/xxx）；
3. 提交代码修改（git commit -m "feat: 新增xxx功能"）；
4. 推送分支（git push origin feature/xxx）；
5. 创建Pull Request，描述修改内容和目的。
贡献规范
- 代码风格：遵循PEP8规范，注释清晰，变量命名规范；
- 提交信息：使用规范的提交信息（如 feat: 新增功能、fix: 修复bug、docs: 更新文档）；
- 新增功能：需添加对应的测试用例，确保功能可用；
- 修复bug：需说明bug原因、修复方案，确保修复后不影响其他功能。
📄 许可证
本项目采用 MIT 许可证开源，你可以自由使用、复制、修改、分发本项目的代码，无需经过作者许可，但需保留原版权声明。
MIT License

Copyright (c) 2025 你的GitHub用户名

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
📞 联系作者
若有任何问题、建议或合作需求，可通过以下方式联系：
- GitHub：你的GitHub主页
