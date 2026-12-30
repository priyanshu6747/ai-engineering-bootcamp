messages = [
    {"role":"assistant", "content":"how may i help you"},
]

messages.append({"role":"user" , "content":"what is rag?"})
print(messages[-1]["content"])