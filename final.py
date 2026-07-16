# ==================== 豆瓣电影综合数据分析（适配多国数据） ====================
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from collections import Counter

# 设置中文显示
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False

print("=" * 40)
print("豆瓣电影数据分析程序启动（多国版本）")
print("=" * 40)

# ==================== 1. 读取CSV ====================
file_name = 'doubandata.csv'

try:
    df = pd.read_csv(file_name, encoding='utf-8')
    print("成功读取文件(utf-8)")
except:
    df = pd.read_csv(file_name, encoding='gbk')
    print("成功读取文件(gbk)")

print("原始数据行数:", df.shape[0])
print("列名列表:", list(df.columns))

# ==================== 2. 提取关键列 ====================
# 如果你的列名有细微差别，请修改下面引号里的文字
col_movie = '电影名'
col_director = '导演'
col_rating = '评分'
col_votes = '评论人数'
col_genre = '类型'
col_country = '国家'
col_release = '发布时间'
col_runtime = '片长'

df_clean = df[[col_movie, col_director, col_rating, col_votes, col_genre, col_country, col_release, col_runtime]].copy()
df_clean.columns = ['电影名', '导演', '评分', '评论人数', '类型', '国家', '发布时间', '片长']

# ==================== 3. 数据清洗 ====================
print("\n开始数据清洗...")

df_clean['评分'] = pd.to_numeric(df_clean['评分'], errors='coerce')
df_clean['评论人数'] = pd.to_numeric(df_clean['评论人数'], errors='coerce')
df_clean['片长'] = pd.to_numeric(df_clean['片长'], errors='coerce')

df_clean['年份'] = df_clean['发布时间'].astype(str).str.extract(r'(\d{4})')
df_clean['年份'] = pd.to_numeric(df_clean['年份'], errors='coerce')

df_clean = df_clean.dropna(subset=['评分', '年份'])
df_clean['年份'] = df_clean['年份'].astype(int)
df_clean['评分'] = df_clean['评分'].astype(float)

print("清洗完成，有效数据:", len(df_clean))

# ==================== 4. 统计分析 ====================
print("\n评分描述性统计:")
print(df_clean['评分'].describe())

print("\n各国电影数量（前10）:")
print(df_clean['国家'].value_counts().head(10))

print("\n评分最高的5部电影:")
print(df_clean.nlargest(5, '评分')[['电影名', '导演', '评分', '评论人数', '年份']])

print("\n评分最低的5部电影:")
print(df_clean.nsmallest(5, '评分')[['电影名', '导演', '评分', '评论人数', '年份']])

# ==================== 5. 导出Excel ====================
df_clean.to_excel('豆瓣电影_清洗结果.xlsx', index=False, encoding='utf-8-sig')
print("\n清洗后的数据已导出为: 豆瓣电影_清洗结果.xlsx")

# ==================== 6. 生成5张图 ====================
print("\n正在生成图表（共5张）...")

# ---- 图1：国家分布（新增！用来证明数据多样性） ----
country_counts = df_clean['国家'].value_counts().head(10)
plt.figure(figsize=(12, 6))
plt.bar(country_counts.index, country_counts.values, color='teal')
plt.title('豆瓣电影国家/地区分布TOP10', fontsize=16)
plt.xlabel('国家/地区')
plt.ylabel('电影数量')
plt.xticks(rotation=15)
plt.grid(axis='y', alpha=0.3)
plt.savefig('0-国家分布图.png', dpi=300)
plt.show()

# ---- 图2：评分分布 ----
plt.figure(figsize=(10, 6))
plt.hist(df_clean['评分'], bins=20, edgecolor='black', color='skyblue')
plt.title('豆瓣电影评分分布图', fontsize=16)
plt.xlabel('评分')
plt.ylabel('电影数量')
plt.grid(axis='y', alpha=0.3)
plt.savefig('1-评分分布图.png', dpi=300)
plt.show()

# ---- 图3：年份趋势 ----
year_counts = df_clean['年份'].value_counts().sort_index()
plt.figure(figsize=(14, 6))
plt.plot(year_counts.index, year_counts.values, marker='o', linestyle='-', color='coral')
plt.title('不同年份电影上映数量趋势', fontsize=16)
plt.xlabel('上映年份')
plt.ylabel('电影数量')
plt.grid(True, alpha=0.3)
plt.savefig('2-年代趋势图.png', dpi=300)
plt.show()

# ---- 图4：评分 vs 评论人数 ----
plt.figure(figsize=(10, 6))
plt.scatter(df_clean['评分'], df_clean['评论人数'], alpha=0.5, c='green')
plt.title('评分 vs 评论人数 散点图', fontsize=16)
plt.xlabel('评分')
plt.ylabel('评论人数')
plt.grid(True, alpha=0.3)
plt.savefig('3-评分与人数散点图.png', dpi=300)
plt.show()

# ---- 图5：类型TOP10 ----
genre_list = []
for g in df_clean['类型'].dropna().astype(str):
    if '/' in g:
        genre_list.extend(g.split('/'))
    else:
        genre_list.append(g)

if genre_list:
    counter = Counter(genre_list)
    top = counter.most_common(10)
    genres, counts = zip(*top)
    plt.figure(figsize=(12, 6))
    plt.bar(genres, counts, color='purple')
    plt.title('豆瓣电影类型TOP10', fontsize=16)
    plt.xlabel('电影类型')
    plt.ylabel('电影数量')
    plt.xticks(rotation=15)
    plt.grid(axis='y', alpha=0.3)
    plt.savefig('4-类型TOP10图.png', dpi=300)
    plt.show()

print("\n程序运行完毕！")
print("生成文件: 豆瓣电影_清洗结果.xlsx")
print("生成图片: 0-国家分布图.png, 1-评分分布图.png, 2-年代趋势图.png, 3-评分与人数散点图.png, 4-类型TOP10图.png")
