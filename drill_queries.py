import sqlite3


def top_departments(db_path):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    query = """
    SELECT d.name, SUM(e.salary) AS total_salary
    FROM employees e
    INNER JOIN departments d
        ON e.dept_id = d.dept_id
    GROUP BY d.dept_id, d.name
    ORDER BY total_salary DESC
    LIMIT 3
    """

    cursor.execute(query)
    result = cursor.fetchall()

    conn.close()
    return result


def employees_with_projects(db_path):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    query = """
    SELECT e.name, p.name
    FROM employees e
    INNER JOIN project_assignments pa
        ON e.emp_id = pa.emp_id
    INNER JOIN projects p
        ON pa.project_id = p.project_id
    """

    cursor.execute(query)
    result = cursor.fetchall()

    conn.close()
    return result


def salary_rank_by_department(db_path):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    query = """
    SELECT employee_name, dept_name, salary, salary_rank
    FROM (
        SELECT
            e.name AS employee_name,
            d.name AS dept_name,
            e.salary AS salary,
            RANK() OVER (
                PARTITION BY e.dept_id
                ORDER BY e.salary DESC
            ) AS salary_rank
        FROM employees e
        INNER JOIN departments d
            ON e.dept_id = d.dept_id
    )
    ORDER BY dept_name ASC, salary_rank ASC
    """

    cursor.execute(query)
    result = cursor.fetchall()

    conn.close()
    return result