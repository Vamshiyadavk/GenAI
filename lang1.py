from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
load_dotenv()
model=init_chat_model("llama-3.3-70b-versatile",
                      model_provider="groq",
                      temperature=0)
print(type(model).__name__)

#invoke to start the model
# resp=model.invoke("what is the capital of India?")
# print(resp.content)
#pip install langchain-groq
#stream
# stream_resp=model.stream("tell me steb by step process to make pulihora")
# stream_resp=model.invoke("tell me step by step process to make pulihora")
# for chunk in stream_resp:
#     # print(chunk.content,end=" ",flush=True)
# print(stream_resp.content)
# batch invoke
batch_resp=model.batch(["capital of India","capital of telangana"])
for resp in batch_resp:
    print(resp.content)
