
from typing import TypedDict, Any

from langgraph.graph import StateGraph, START, END

from groq_client import ask_groq
from schemas import (
    ChurnAssessment,
    EarlyWarning,
    RetentionPlan,
    FinalAnalysis
)


class ChurnState(TypedDict, total=False):
    customer: dict[str, Any]
    assessment: dict
    early_warning: dict
    retention_plan: dict
    final_report: dict


# AGENT 1: CHURN RISK ASSESSMENT

def churn_agent(state: ChurnState):

    customer = state["customer"]

    system_prompt = """
    You are a senior customer churn risk analyst.

    Analyse the supplied customer information.

    Estimate churn risk using:
    - Customer tenure
    - Monthly charges
    - Contract type
    - Complaints
    - Usage decline
    - Late payments
    - Satisfaction
    - Technical support

    Generate a risk score from 0 to 100.

    0 means very low risk.
    100 means very high risk.

    This is an estimated assessment, not a calibrated
    statistical probability.

    Do not assume the customer has already churned.
    """

    user_prompt = f"""
    Analyse this customer:

    {customer}
    """

    result = ask_groq(
        system_prompt,
        user_prompt,
        ChurnAssessment
    )

    return {
        "assessment": result.model_dump()
    }


# AGENT 2: EARLY WARNING DETECTION

def warning_agent(state: ChurnState):

    customer = state["customer"]
    assessment = state["assessment"]

    system_prompt = """
    You are an early warning detection specialist.

    Identify customer behaviours that could indicate
    future dissatisfaction or possible churn.

    Consider declining usage, complaints, payment
    behaviour, satisfaction and contract information.

    Do not invent information.
    """

    user_prompt = f"""
    Customer details:
    {customer}

    Risk assessment:
    {assessment}
    """

    result = ask_groq(
        system_prompt,
        user_prompt,
        EarlyWarning
    )

    return {
        "early_warning": result.model_dump()
    }


# AGENT 3: RETENTION STRATEGY

def retention_agent(state: ChurnState):

    customer = state["customer"]
    assessment = state["assessment"]
    warning = state["early_warning"]

    system_prompt = """
    You are a customer retention strategist.

    Create practical and personalised retention actions.

    Consider:
    - Customer satisfaction
    - Service complaints
    - Payment difficulties
    - Contract type
    - Usage decline

    Do not promise discounts or benefits that have
    not been authorised.
    """

    user_prompt = f"""
    Customer:
    {customer}

    Risk assessment:
    {assessment}

    Early warning:
    {warning}

    Recommend a suitable retention strategy.
    """

    result = ask_groq(
        system_prompt,
        user_prompt,
        RetentionPlan
    )

    return {
        "retention_plan": result.model_dump()
    }


# AGENT 4: SUPERVISOR / EXECUTIVE REPORT

def supervisor_agent(state: ChurnState):

    system_prompt = """
    You are a senior customer analytics supervisor.

    Review the outputs of the previous three agents.

    Prepare a concise executive report.

    Preserve the original risk score and risk level
    from the churn assessment.

    Do not introduce unsupported customer information.
    """

    user_prompt = f"""
    Customer:
    {state["customer"]}

    Churn assessment:
    {state["assessment"]}

    Early warning:
    {state["early_warning"]}

    Retention plan:
    {state["retention_plan"]}

    Generate the final executive report.
    """

    result = ask_groq(
        system_prompt,
        user_prompt,
        FinalAnalysis
    )

    return {
        "final_report": result.model_dump()
    }


# LANGGRAPH WORKFLOW

workflow = StateGraph(ChurnState)

workflow.add_node("churn_agent", churn_agent)
workflow.add_node("warning_agent", warning_agent)
workflow.add_node("retention_agent", retention_agent)
workflow.add_node("supervisor_agent", supervisor_agent)

workflow.add_edge(START, "churn_agent")
workflow.add_edge("churn_agent", "warning_agent")
workflow.add_edge("warning_agent", "retention_agent")
workflow.add_edge("retention_agent", "supervisor_agent")
workflow.add_edge("supervisor_agent", END)

churn_graph = workflow.compile()


def analyse_customer(customer: dict):

    result = churn_graph.invoke({
        "customer": customer
    })

    return result
