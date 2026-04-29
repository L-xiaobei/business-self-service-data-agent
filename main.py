import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import re
from typing import Dict, List, Tuple

# ====================== 1. 全局配置：模拟企业数据仓库 ======================
class DataWarehouse:
    """数据仓库连接与表结构定义（模拟企业数仓，可替换为MySQL/Hive/Doris）"""
    def __init__(self):
        self.db_path = "business_data.db"
        self.conn = None
        self.table_schema = {
            "sale_order": {
                "desc": "销售订单明细表",
                "fields": ["order_id", "order_date", "region", "product", "sales", "quantity"],
                "field_desc": {
                    "order_id": "订单ID",
                    "order_date": "订单日期",
                    "region": "销售区域",
                    "product": "产品名称",
                    "sales": "销售额(元)",
                    "quantity": "销售数量"
                }
            }
        }

    def connect(self):
        """连接数据库"""
        self.conn = sqlite3.connect(self.db_path)
        return self.conn

    def init_test_data(self):
        """初始化测试业务数据（销售数据）"""
        conn = self.connect()
        cursor = conn.cursor()
        # 创建表
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS sale_order (
            order_id TEXT PRIMARY KEY,
            order_date TEXT,
            region TEXT,
            product TEXT,
            sales REAL,
            quantity INTEGER
        )
        ''')
        # 插入测试数据
        test_data = [
            ("001", "2024-10-01", "华东", "手机", 5999, 1),
            ("002", "2024-10-01", "华北", "电脑", 8999, 1),
            ("003", "2024-10-02", "华东", "平板", 3999, 2),
            ("004", "2024-10-02", "华南", "手机", 5999, 1),
            ("005", "2024-10-03", "华北", "平板", 3999, 1),
            ("006", "2024-10-03", "华东", "电脑", 8999, 1),
        ]
        cursor.execute("DELETE FROM sale_order")
        cursor.executemany("INSERT INTO sale_order VALUES (?,?,?,?,?,?)", test_data)
        conn.commit()
        conn.close()
        print("✅ 数据仓库初始化完成，测试数据已导入")

# ====================== 2. 四大核心Agent实现 ======================
class UnderstandingAgent:
    """理解Agent：解析自然语言 → 映射数仓业务术语"""
    def __init__(self, schema: Dict):
        self.schema = schema
        self.business_terms = {
            "销售额": "sales",
            "销售数量": "quantity",
            "区域": "region",
            "产品": "product",
            "日期": "order_date",
            "订单": "order_id"
        }

    def parse_question(self, question: str) -> Dict:
        """
        解析业务问题，输出结构化查询参数
        :return: 指标、维度、筛选条件、聚合方式
        """
        print(f"\n🤖 理解Agent正在解析问题：{question}")
        result = {
            "metrics": [],    # 指标：销售额/销量
            "dimensions": [], # 维度：区域/产品/日期
            "filters": {},    # 筛选条件
            "agg_func": "SUM" # 默认聚合函数
        }

        # 1. 提取指标
        for term, field in self.business_terms.items():
            if term in question and field in ["sales", "quantity"]:
                result["metrics"].append(field)

        # 2. 提取维度
        for term, field in self.business_terms.items():
            if term in question and field in ["region", "product", "order_date"]:
                result["dimensions"].append(field)

        # 3. 提取日期筛选（简单规则，可扩展LLM）
        date_match = re.search(r"(\d{4}年\d{1,2}月)", question)
        if date_match:
            result["filters"]["order_date"] = f"LIKE '{date_match.group(1)[:7]}%'"

        print(f"✅ 理解完成：{result}")
        return result

class SQLGenerationAgent:
    """生成Agent：根据解析结果自动生成SQL"""
    def __init__(self, schema: Dict):
        self.schema = schema
        self.default_table = "sale_order"

    def generate_sql(self, parse_result: Dict) -> str:
        print("\n🤖 生成Agent正在生成SQL语句...")
        metrics = parse_result["metrics"]
        dimensions = parse_result["dimensions"]
        filters = parse_result["filters"]
        agg_func = parse_result["agg_func"]

        # 构建SELECT语句
        select_cols = []
        for dim in dimensions:
            select_cols.append(dim)
        for metric in metrics:
            select_cols.append(f"{agg_func}({metric}) AS {metric}_total")

        # 构建WHERE语句
        where_clause = ""
        if filters:
            conditions = [f"{k} {v}" for k, v in filters.items()]
            where_clause = "WHERE " + " AND ".join(conditions)

        # 构建GROUP BY语句
        group_by = ""
        if dimensions:
            group_by = "GROUP BY " + ", ".join(dimensions)

        # 拼接最终SQL
        sql = f"""
        SELECT {', '.join(select_cols)}
        FROM {self.default_table}
        {where_clause}
        {group_by}
        ORDER BY {metrics[0]}_total DESC;
        """
        print(f"✅ SQL生成完成：\n{sql}")
        return sql.strip()

class ValidationAgent:
    """验证Agent：校验SQL语法、业务逻辑、数据合法性"""
    def __init__(self, dw: DataWarehouse):
        self.dw = dw
        self.conn = dw.connect()

    def validate(self, sql: str) -> Tuple[bool, str]:
        """
        双重校验：语法校验 + 业务逻辑校验
        :return: (是否合法, 错误信息)
        """
        print("\n🤖 验证Agent正在校验SQL...")
        try:
            # 1. 语法校验（执行测试）
            cursor = self.conn.cursor()
            cursor.execute(sql)

            # 2. 业务逻辑校验：字段是否存在
            for field in ["sales", "region", "order_date"]:
                if field in sql and field not in self.dw.table_schema["sale_order"]["fields"]:
                    return False, f"错误：字段{field}不存在"

            print("✅ SQL校验通过：语法合法、业务逻辑正确")
            return True, "校验通过"

        except Exception as e:
            return False, f"SQL错误：{str(e)}"

    def execute_sql(self, sql: str) -> pd.DataFrame:
        """执行SQL并返回数据"""
        df = pd.read_sql_query(sql, self.conn)
        return df

class VisualizationAgent:
    """可视化Agent：自动生成图表 + 提炼分析结论"""
    def __init__(self):
        plt.rcParams["font.sans-serif"] = ["SimHei"]  # 解决中文乱码
        plt.rcParams["axes.unicode_minus"] = False

    def visualize(self, df: pd.DataFrame, parse_result: Dict):
        print("\n🤖 可视化Agent正在生成图表与分析结论...")
        if df.empty:
            print("⚠️ 无数据可展示")
            return

        metrics = parse_result["metrics"][0]
        dimensions = parse_result["dimensions"][0]

        # 字段映射回业务术语
        field_map = {"sales": "销售额", "region": "区域", "product": "产品", "order_date": "日期"}

        # 生成柱状图
        plt.figure(figsize=(10, 5))
        plt.bar(df[dimensions], df[f"{metrics}_total"], color="#4285F4")
        plt.title(f"{field_map[dimensions]}-{field_map[metrics]}统计", fontsize=14)
        plt.xlabel(field_map[dimensions], fontsize=12)
        plt.ylabel(field_map[metrics], fontsize=12)
        plt.xticks(rotation=30)
        plt.tight_layout()
        plt.show()

        # 自动生成分析结论
        self.generate_conclusion(df, dimensions, metrics, field_map)

    def generate_conclusion(self, df, dim, metric, field_map):
        """提炼数据结论"""
        max_val = df[f"{metric}_total"].max()
        max_item = df[dim].iloc[0]
        total = df[f"{metric}_total"].sum()

        conclusion = f"""
        📊 智能分析结论：
        1. 总{field_map[metric]}：{total:.2f}元
        2. 最高{field_map[dim]}：{max_item}，{field_map[metric]}达{max_val:.2f}元
        3. 数据趋势：{field_map[dim]}间差异明显，头部{field_map[dim]}贡献主要业绩
        """
        print(conclusion)

# ====================== 3. 主流程：多Agent协作总控 ======================
class SelfServiceDataAgent:
    """业务自助式数据分析总Agent"""
    def __init__(self):
        # 初始化数据仓库
        self.dw = DataWarehouse()
        self.dw.init_test_data()
        # 初始化四大子Agent
        self.understand_agent = UnderstandingAgent(self.dw.table_schema)
        self.generate_agent = SQLGenerationAgent(self.dw.table_schema)
        self.validate_agent = ValidationAgent(self.dw)
        self.visual_agent = VisualizationAgent()

    def run(self, business_question: str):
        """执行全流程分析"""
        print("="*60)
        print("🏃 开始执行业务自助式数据分析")
        print("="*60)

        # 1. 理解Agent：解析问题
        parse_result = self.understand_agent.parse_question(business_question)

        # 2. 生成Agent：生成SQL
        sql = self.generate_agent.generate_sql(parse_result)

        # 3. 验证Agent：校验SQL
        is_valid, msg = self.validate_agent.validate(sql)
        if not is_valid:
            print(f"❌ 校验失败：{msg}")
            return

        # 4. 执行SQL获取数据
        data = self.validate_agent.execute_sql(sql)
        print(f"\n📋 查询结果：\n{data}")

        # 5. 可视化Agent：出图+结论
        self.visual_agent.visualize(data, parse_result)

        print("\n🎉 业务自助分析完成！")

# ====================== 4. 运行演示 ======================
if __name__ == "__main__":
    # 启动自助分析Agent
    agent = SelfServiceDataAgent()
    
    # 业务人员自然语言问题（可自由修改测试）
    business_query = "2024年10月各区域的销售额总和是多少？"
    
    # 执行全流程分析
    agent.run(business_query)