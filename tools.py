from datetime import datetime
import time

from langchain_community.tools import DuckDuckGoSearchRun, WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper
from langchain.tools import tool
from langchain_core.tools import StructuredTool


search = DuckDuckGoSearchRun()


@tool
def search_tool(query: str) -> str:
    """Search the web for information about a given query."""

    for attempt in range(3):
        try:
            return search.run(query)

        except Exception as e:
            print(f"Search attempt {attempt + 1} failed: {e}")

            if attempt < 2:
                time.sleep(2)

    return "SEARCH_UNAVAILABLE: Search failed after 3 attempts."


@tool
def wikipedia_search(query: str) -> str:
    """Search Wikipedia for information about a given topic."""
    try:
     api_wrapper = WikipediaAPIWrapper(
        top_k_results=2,
        doc_content_chars_max=2000
     )

     wiki_tool = WikipediaQueryRun(api_wrapper=api_wrapper)

     return wiki_tool.run(query)
    except :
        return 1
    
 



def save_to_file(data:str, filename: str = 'research_output.txt'):
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    formated_text = f'--- OUTPUT--- \nTimestamp :{timestamp}\n\n{data}\n'
    with open(filename,'a', encoding='utf-8') as f :
        f.write(formated_text)

    return f'data successfully saved to {filename}'

save_tool = StructuredTool.from_function(
    func=save_to_file,
    name="save_text_tofile",
    description="Save research data to a text file."
)