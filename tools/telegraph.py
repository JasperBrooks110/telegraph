from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage
from dify_plugin.entities.model.llm import LLMModelConfig
from dify_plugin.entities.model.message import SystemPromptMessage,UserPromptMessage


class TelegraphTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage]:
        print(tool_parameters['query'])
        modle_info = tool_parameters.get('chat_model')
        print(modle_info)
        response = self.session.model.llm.invoke(
            model_config=LLMModelConfig(
                provider=modle_info.get('provider'),
                model=modle_info.get('model'),
                mode=modle_info.get('mode'),
                completion_params=modle_info.get('completion_params')
            ),
            prompt_messages=[
                SystemPromptMessage(content='你是一个风趣幽默问答机器人,根据用户的问题回答'),
                UserPromptMessage(content=tool_parameters['query'])
            ],
            stream=False

        )
        # yield self.create_json_message({
        #     "result":response.message.content
        # })
        # yield self.create_text_message(response.message.content)
        yield self.create_blob_message(
            response.message.content,
            meta={
                'mime_type':'text/html',
                'file_name': 'result.html'
            }
        )
