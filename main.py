from langgraph.graph import StateGraph, START, END
from typing import TypedDict

class TemperatureState(TypedDict):
    celsius_temp: float
    fahrenheit_temp: float
    weather_label: str

def convert_temp(state: TemperatureState) -> TemperatureState:
    celsius_temp = state['celsius_temp']

    fahrenheit_temp = (celsius_temp * 9/5) + 32

    state['fahrenheit_temp'] = round(fahrenheit_temp, 2)

    return state

def add_label(state: TemperatureState) -> TemperatureState:
    fahrenheit_temp = state['fahrenheit_temp']

    weather_label = ''

    if(fahrenheit_temp < 15):
        weather_label = 'cool'
    elif(fahrenheit_temp < 70):
        weather_label = 'mild'
    elif(fahrenheit_temp < 95):
        weather_label = 'hot'
    else:
        weather_label = 'extream hot'

    state['weather_label'] = weather_label

    return state

graph = StateGraph(TemperatureState)

graph.add_node('convert_temp', convert_temp)

graph.add_node('add_label', add_label)

graph.add_edge(START, 'convert_temp')
graph.add_edge('convert_temp', 'add_label')
graph.add_edge('add_label', END)

workflow = graph.compile()

initial_state = { 'celsius_temp': 24 }

final_state = workflow.invoke(initial_state)

print(final_state)


