import operator
from dataclasses import dataclass, field
from typing import Optional

from typing_extensions import Annotated


@dataclass(kw_only=True)
class SummaryState:
    research_topic: Optional[str] = field(default=None)  # Report topic
    search_query: Optional[str] = field(default=None)  # Search query
    web_research_results: Annotated[list, operator.add] = field(default_factory=list)
    sources_gathered: Annotated[list, operator.add] = field(default_factory=list)
    research_loop_count: int = field(default=0)  # Research loop count
    running_summary: Optional[str] = field(default=None)  # Final report


@dataclass(kw_only=True)
class SummaryStateInput:
    research_topic: Optional[str] = field(default=None)  # Report topic


@dataclass(kw_only=True)
class SummaryStateOutput:
    running_summary: Optional[str] = field(default=None)  # Final report
