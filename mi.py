from crewai import Agent, Task, Crew, Process
from langchain_xai import ChatXAI  # 或 ChatOpenAI
import os

# 设置 API Key
os.environ["XAI_API_KEY"] = "你的xAI Key"   # 或 OPENAI_API_KEY

llm = ChatXAI(model="grok-4")  # 或 "grok-4.3" 等最新模型

# ==================== 定义 Agent ====================
reviewer = Agent(
    role="资深代码审查专家",
    goal="严格按照公司代码规范审查代码，发现问题并提出改进建议",
    backstory="你有10年大厂后端经验，对代码规范、性能、安全极度敏感",
    llm=llm,
    verbose=True
)

refactorer = Agent(
    role="代码重构专家",
    goal="根据审查意见生成符合最新架构规范的重构代码",
    backstory="你精通设计模式和现代Python/Go最佳实践，能写出干净、可维护的代码",
    llm=llm,
    verbose=True
)

tester = Agent(
    role="自动化测试验证专家",
    goal="为重构后的代码生成单元测试并验证正确性",
    backstory="你擅长编写pytest测试，确保代码功能不变且质量提升",
    llm=llm,
    verbose=True
)

# ==================== 定义任务 ====================
task1 = Task(
    description="审查以下代码变更，列出所有规范问题、技术债和改进点：\n{code_diff}",
    expected_output="详细的代码审查报告（问题列表 + 严重程度）",
    agent=reviewer
)

task2 = Task(
    description="根据审查报告，生成完整重构后的代码，并说明修改点",
    expected_output="重构后的完整代码 + 修改说明",
    agent=refactorer
)

task3 = Task(
    description="为重构代码编写单元测试，并给出测试通过/失败分析",
    expected_output="测试代码 + 执行结果总结",
    agent=tester
)

# ==================== 组建 Crew ====================
crew = Crew(
    agents=[reviewer, refactorer, tester],
    tasks=[task1, task2, task3],
    process=Process.sequential,   # 顺序执行，可改 hierarchical
    verbose=2
)

# 运行示例
result = crew.kickoff(inputs={
    "code_diff": "这里粘贴你的Git diff代码..."
})

print(result)