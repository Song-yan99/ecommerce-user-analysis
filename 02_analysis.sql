-- 电商用户行为分析 SQL 查询
-- 基于 Python 清洗后导入 MySQL 的数据
-- 分析内容：用户流量、转化漏斗、交易统计、热门商品

-- ===================== 1. 基础流量统计 =====================
-- 总访问量 PV
SELECT COUNT(*) AS pv
FROM user_behavior
WHERE event = 'view';

-- 独立用户数 UV
SELECT COUNT(DISTINCT user_id) AS uv
FROM user_behavior;

-- 总交易次数
SELECT COUNT(*) AS transaction_count
FROM user_behavior
WHERE event = 'transaction';

-- 整体转化率（交易 / 浏览）
SELECT
    ROUND(
        (SELECT COUNT(*) FROM user_behavior WHERE event = 'transaction') * 100.0
        /
        (SELECT COUNT(*) FROM user_behavior WHERE event = 'view'),
        2
    ) AS conversion_rate;

-- ===================== 2. 用户行为漏斗 =====================
SELECT
    event,
    COUNT(*) AS count
FROM user_behavior
GROUP BY event
ORDER BY
    CASE event
        WHEN 'view' THEN 1
        WHEN 'addtocart' THEN 2
        WHEN 'transaction' THEN 3
        ELSE 4
    END;

-- ===================== 3. 每日访问量趋势 =====================
SELECT
    date,
    COUNT(*) AS daily_pv
FROM user_behavior
GROUP BY date
ORDER BY date;

-- ===================== 4. 每小时访问高峰 =====================
SELECT
    hour,
    COUNT(*) AS hourly_pv
FROM user_behavior
GROUP BY hour
ORDER BY hour;

-- ===================== 5. 热门商品（浏览量TOP10） =====================
SELECT
    item_id,
    COUNT(*) AS view_count
FROM user_behavior
WHERE event = 'view'
GROUP BY item_id
ORDER BY view_count DESC
LIMIT 10;

-- ===================== 6. 交易最多的商品 =====================
SELECT
    item_id,
    COUNT(*) AS buy_count
FROM user_behavior
WHERE event = 'transaction'
GROUP BY item_id
ORDER BY buy_count DESC
LIMIT 10;