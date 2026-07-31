Sql的常用语句
基础语句格式：
select * from table_name where condition order by column_name limit offset

常用操作：
1. 查询数据
SELECT column1, column2 FROM table_name WHERE condition ORDER BY column_name DESC LIMIT 10;
-- 示例：查询用户表中年龄大于25的用户，按年龄降序排列，返回前5条
SELECT name, age FROM users WHERE age > 25 ORDER BY age DESC LIMIT 5;

2. 插入数据
INSERT INTO table_name (column1, column2) VALUES (value1, value2);
-- 示例：向用户表中添加新用户，指定用户名和邮箱
INSERT INTO users (name, email, age) VALUES ('张三', 'zhangsan@example.com', 25);

3. 更新数据
UPDATE table_name SET column1 = value1 WHERE condition;
-- 示例：将ID为1的用户的年龄更新为26岁
UPDATE users SET age = 26 WHERE id = 1;

4. 删除数据
DELETE FROM table_name WHERE condition;
-- 示例：删除邮箱无效的用户记录
DELETE FROM users WHERE email IS NULL OR email = '';

5. 创建表
CREATE TABLE table_name (
    id INT PRIMARY KEY,
    name VARCHAR(100),
    age INT
);
-- 示例：创建一个用户表，包含ID、用户名、邮箱和年龄字段
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(255) UNIQUE,
    age INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

6. 修改表结构
ALTER TABLE table_name ADD COLUMN new_column VARCHAR(50);
-- 示例：给用户表添加一个手机号字段
ALTER TABLE users ADD COLUMN phone VARCHAR(20);

7. 删除表
DROP TABLE table_name;
-- 示例：删除临时表
DROP TABLE temporary_users;


常用指令：
列的别名
SELECT column_name AS alias_name FROM table_name;
-- 示例：查询用户表中的用户名，并将其别名为alias_name
SELECT ename"Name", sal*12"Annual Salary" FROM emp;

级联操作
SELECT ename, job, ename||' - '||job AS "Employee Job" FROM emp;
-- 示例：查询员工表中的姓名和职位，并将其拼接为一个新的列"Employee Job"
SELECT ename, job, CONCAT(ename, ' - ', job) AS "Employee Job" FROM emp;

消除重复行
SELECT DISTINCT column_name FROM table_name;
-- 示例：查询用户表中所有不同的年龄
SELECT DISTINCT age FROM users;

WHERE后的条件
= 等于
> 大于
< 小于
>= 大于等于
<= 小于等于
<> 不等于
BETWEEN ... AND ... 在某个范围内
IN/NOT IN (value1, value2, ...) 在指定的值中
LIKE '%pattern%' 模糊匹配
IS NULL/IS NOT NULL 检查是否为空

ORDER BY排序
DESC 降序
ASC 升序

典型的单行函数
大小写操作
LOWER('SQL Course')转小写
UPPER('sql course')转大写
INITCAP('SQL Course')单词首字母转大写
CONCAT('SQL', ' ', 'Course')字符串连接
SUBSTR('SQL Course', 1, 3)截取字符串
TRIM('   SQL Course   ')去除字符串两端空格
LENGTH('SQL Course')获取字符串长度
INSTR('SQL Course', 'Course')查找子字符串位置
ROUND(123.456, 2)四舍五入，保留2位小数123.46
TRUNC(123.456, 2)截断数字，保留2位小数123.45

常用日期函数
CURRENT_DATE 获取当前日期
CURRENT_TIMESTAMP 获取当前时间戳
DATEADD('day', 1, CURRENT_DATE) 日期加减操作
DATEDIFF('day', '2024-01-01', CURRENT_DATE) 计算两个日期之间的天数差
SYSDATE 获取系统日期

常用转换函数
Number(TO_NUMBER/TO_CHAR)CHAR 数字与字符串之间的转换
CHAR(TO_DATE/TO_CHAR)DATE 日期与字符串之间的转换
--示例 SELECT ename, hiredate, TO_CHAR(hiredate, 'YYYY-MM-DD') AS hire_date_str FROM emp;
--示例 SELECT ename, sal, TO_CHAR(sal,'$99999.00') AS Salary FROM emp;
TO_NUMBER的格式类型：
9 代表一个数字
0 代表一个数字，如果没有则显示为0
$ 代表美金符号
L 代表本地货币符号
. 代表小数点
, 代表千分位分隔符

典型的分组函数
AVG(column_name) 计算平均值
COUNT(column_name) 计算行数 
SUM(column_name) 计算总和
MAX(column_name) 获取最大值
MIN(column_name) 获取最小值
GROUP BY column_name 按指定列进行分组

分组函数示例：
-- 按部门分组，计算每个部门的平均薪资
SELECT department, AVG(salary) AS avg_salary FROM employees GROUP BY department;

-- 按城市分组，统计每个城市的员工数量
SELECT city, COUNT(*) AS employee_count FROM employees GROUP BY city;

-- 按产品类别分组，计算每个类别的销售总额
SELECT category, SUM(sales_amount) AS total_sales FROM orders GROUP BY category;

-- 按月份分组，找到每个月的最高销售额
SELECT DATE_FORMAT(order_date, '%Y-%m') AS month, MAX(sales_amount) AS max_sales 
FROM orders GROUP BY month;

-- 分组后再筛选，只显示平均薪资高于5000的部门
SELECT department, AVG(salary) AS avg_salary 
FROM employees 
GROUP BY department 
HAVING avg_salary > 5000;

表的连接操作
自连接
等值连接
外连接（左连接，右链接，全连接）

连接操作示例：
-- 1. 自连接：同一表内不同行之间的关联
-- 假设有employees表，包含员工ID、姓名和经理ID
SELECT e.name, m.name
FROM employees e
JOIN employees m ON e.manager_id = m.id;

-- 2. 等值连接：基于相等条件的表连接
-- 查询员工及其部门信息
SELECT e.name, d.department_name
FROM employees e
JOIN departments d ON e.department_id = d.id;

-- 3. 左连接：保留左表所有记录，右表匹配的记录
-- 查询所有员工及其部门（包括没有部门的员工）
SELECT e.name, d.department_name
FROM employees e
LEFT JOIN departments d ON e.department_id = d.id;

-- 4. 右连接：保留右表所有记录，左表匹配的记录
-- 查询所有部门及其员工（包括没有员工的部门）
SELECT e.name, d.department_name
FROM employees e
RIGHT JOIN departments d ON e.department_id = d.id;

-- 5. 全连接：保留左右两表的所有记录
-- 查询所有员工和部门，没有匹配的显示NULL
SELECT e.name, d.department_name
FROM employees e
FULL JOIN departments d ON e.department_id = d.id;
