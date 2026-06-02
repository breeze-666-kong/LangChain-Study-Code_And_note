from langchain_core.prompts import PromptTemplate
tem= PromptTemplate.from_template("你是{role},请回答{question}")
tem1= tem.invoke({"role":"语文老师", "question":"你叫什么"})
print(type(tem1))#<class 'langchain_core.prompt_values.StringPromptValue'>
print(tem1.to_string())#你是语文老师,请回答你叫什么
print(tem1.to_messages())#[HumanMessage(content='你是语文老师,请回答你叫什么', additional_kwargs={}, response_metadata={})]
print(type(tem1.to_messages()))#<class 'list'>
#partial
tem2= tem.partial(role="数学老师")
print(type(tem2))#<class 'langchain_core.prompts.prompt.PromptTemplate'>
result= tem2.format(question="你叫什么")
print(result)#你是数学老师,请回答你叫什么
print(type(result))#<class 'str'>