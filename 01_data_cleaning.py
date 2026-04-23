import pandas as pd

# 读取用户行为数据 events.csv
events = pd.read_csv("events.csv")
print("events.csv 读取成功！数据形状：", events.shape)
print("\n前5行数据预览：")
print(events.head())

# 时间戳转换
events['timestamp'] = pd.to_datetime(events['timestamp'], unit='ms')

# 提取时间特征
events['date'] = events['timestamp'].dt.date
events['hour'] = events['timestamp'].dt.hour
events['weekday'] = events['timestamp'].dt.weekday

print("\n处理后前5行数据：")
print(events[['timestamp','date','hour','weekday','visitorid','event','itemid']].head())

# 去重
events = events.drop_duplicates()
print("\n去重后数据形状：", events.shape)

# 删除关键列缺失的数据
events = events.dropna(subset=['visitorid','itemid','event','timestamp'])
print("删除缺失值后数据形状：", events.shape)

# 重命名列名
events.rename(columns={
    'visitorid':'user_id',
    'itemid':'item_id'
}, inplace=True)

print("\n清洗完成！列名：")
print(events.columns.tolist())

# ----------------------
# 处理商品属性表
# ----------------------
print("\n===== 处理商品属性表 =====")

item1 = pd.read_csv("item_properties_part1.csv")
item2 = pd.read_csv("item_properties_part2.csv")
item_prop = pd.concat([item1, item2], ignore_index=True)

print("合并后商品数据形状：", item_prop.shape)

item_prop['timestamp'] = pd.to_datetime(item_prop['timestamp'], unit='ms')
item_prop = item_prop.sort_values('timestamp').drop_duplicates(subset=['itemid','property'], keep='last')

item_prop.rename(columns={'itemid':'item_id'}, inplace=True)

print("去重后商品数据形状：", item_prop.shape)
print("\n商品数据前5行：")
print(item_prop[['item_id','property','value']].head())

# ----------------------
# 处理商品类别表
# ----------------------
print("\n===== 处理商品类别表 =====")

category = pd.read_csv("category_tree.csv")
print("类别表原始形状：", category.shape)

category['parentid'] = category['parentid'].fillna(-1).astype(int)
category.rename(columns={'categoryid':'category_id','parentid':'parent_category_id'}, inplace=True)

print("处理后类别表形状：", category.shape)
print("\n类别表前5行：")
print(category.head())

# ----------------------
# 导入 MySQL 数据库
# ----------------------
from sqlalchemy import create_engine

# 数据库连接信息
MYSQL_USER = "root"
MYSQL_PASSWORD = "123456"
MYSQL_HOST = "localhost"
MYSQL_PORT = "3306"
MYSQL_DB = "ecommerce"

engine = create_engine(f"mysql+pymysql://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}:{MYSQL_PORT}/{MYSQL_DB}?charset=utf8mb4")

print("\n正在导入数据到MySQL...")

# 导入用户行为表
events.to_sql(
    name="user_behavior",
    con=engine,
    if_exists="replace",
    index=False,
    chunksize=10000
)

# 导入商品信息表
item_prop.to_sql(
    name="item_info",
    con=engine,
    if_exists="replace",
    index=False,
    chunksize=10000
)

# 导入类别表
category.to_sql(
    name="category_tree",
    con=engine,
    if_exists="replace",
    index=False
)

print("✅ 数据全部成功导入MySQL！")