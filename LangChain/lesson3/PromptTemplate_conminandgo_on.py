from langchain_core.prompts import PromptTemplate
tem= PromptTemplate(template="你是{role}",
                    input_variables=['role'],
                    partial_variables={'role':'语文老师'}
                    )
print(tem.format())
result= tem.format(role="数学老师")
print(result)


##from_template方法
tem1= PromptTemplate.from_template("你是{role}")
result1= tem1.format(role="语文老师")
print(result1)
#组合提示词
tem2= PromptTemplate.from_template("你是{gender}")
tem3= PromptTemplate.from_template("你是{role}")
all_tem= tem2+tem3
all= all_tem.format(gender="男",role="语文老师")
print(all)