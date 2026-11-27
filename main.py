
from dotenv import load_dotenv
from pydantic import BaseModel

from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import PydanticOutputParser
from langchain.agents import create_agent
from tools import search_tool, wikipedia_search , save_tool

load_dotenv()




# 1. Define the expected response structure
class ResearchResponse(BaseModel):
    topic: str
    summary: str
    sources: list[str]
    conclusion: str
    toolsUsed: list[str]


# 2. Initialize the language model
llm = ChatOpenAI(model="gpt-4o-mini")


querry = input('what can i research for u ?')



# 3. Create the output parser
parser = PydanticOutputParser(
    pydantic_object=ResearchResponse
)

tools =[search_tool,wikipedia_search, save_tool]
# 4. Create the agent
agent = create_agent(
    model=llm,
    tools= tools,
    system_prompt=f"""
    You are a research assistant that helps generate research papers.
    Answer the provided query and go in details.
    Organize the summary into clear paragraphs.
    Aim for at least 500 words in the summary.

    Follow this output format:
    {parser.get_format_instructions()}
    """
)


# 5. Execute the agent
response = agent.invoke({
    "messages": [
        {
            "role": "user",
            "content": querry
        }
    ]
})

strresponse= parser.parse(response.get('messages')[-1].content)  #-1 to get the last element in the list 

try :
 print(strresponse)
except Exception as e:
   print('this is an error, u Stupid', e )
