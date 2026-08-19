import time
from typing import List

from app.models.banking_models import AgentExecutionMetric


class AgentActivationTracker:
    def __init__(self):
        self.activated_agents: List[str] = []
        self.metrics: List[AgentExecutionMetric] = []
        self._start_time: float = 0.0

    def start(self) -> None:
        self._start_time = time.perf_counter()

    def stop(self) -> float:
        return round(time.perf_counter() - self._start_time, 3)

    def start_agent(self, agent_name: str) -> float:
        if agent_name not in self.activated_agents:
            self.activated_agents.append(agent_name)
        return time.perf_counter()

    def end_agent(self, agent_name: str, start_time: float, status: str = "success", notes: str = ""):
        elapsed = round(time.perf_counter() - start_time, 3)

        metric = AgentExecutionMetric(
            agent_name=agent_name,
            status=status,
            execution_time_seconds=elapsed,
            notes=notes
        )

        self.metrics.append(metric)

    def get_activated_agents(self) -> List[str]:
        return self.activated_agents

    def get_metrics(self) -> List[AgentExecutionMetric]:
        return self.metrics


PerformanceMonitor = AgentActivationTracker