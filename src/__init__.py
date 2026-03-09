import math

from src.beamSearch.main import beamMain
from src.depthSearch.main import depthMain
from src.widthSearch.main import widthMain
from src.parallelSearch.main import parallelMain

from src.matplotlibGraph.main import graph, graphShow

from src.tabulateGraph.main import compilateDate
from tqdm import tqdm
import time


def main():
    cicle =1200
    stateList=stateGeneration()
    
    mu_beamList=[]
    d_beamList = []
    
    mu_depthList=[]
    d_depthList = []
    
    mu_widthList=[]
    d_widthList = []
    
    mu_parallelList=[]
    d_parallelList = []
    steps=3
    
    for i in tqdm(stateList):
        steps+=1
        beamList = beamMain(i,circle=cicle)
        sredList = calculate_mu_sigma(beamList)
        mu_beamList.append(sredList[0])
        d_beamList.append(sredList[1])
        time.sleep(0.5)

        depthList = depthMain(i,circle=cicle)
        sredList = calculate_mu_sigma(depthList)
        mu_depthList.append(sredList[0])
        d_depthList.append(sredList[1])
        time.sleep(0.5)
        

        widthList = widthMain(i,circle=cicle)
        sredList = calculate_mu_sigma_wight(widthList)
        mu_widthList.append(sredList[0])
        d_widthList.append(sredList[1])
        time.sleep(0.5)
        
        parallelList = parallelMain(i,circle=cicle)
        sredList = calculate_mu_sigma(parallelList)
        mu_parallelList.append(sredList[0])
        d_parallelList.append(sredList[1])
        time.sleep(0.5)
    
    compilateDate(mu_beamList,d_beamList,mu_depthList,d_depthList,mu_widthList,d_widthList,mu_parallelList,d_parallelList)
    
    graph(d_beamList, color='blue')
    graph(d_depthList, color='green')
    graph(d_widthList, color='purple')
    graph(d_parallelList, color='orange')
    
    graphShow()
         
    
    
def calculate_mu_sigma(h):
    
    
    N=len(h)
    
    mu = (sum(hi for hi in h))/N

    sigma  = math.sqrt((sum((mu - hi)**2 for hi in h))/(N - 1))
    
    # sigma = math.sqrt(variance)
    
    return [mu, sigma]
    
def calculate_mu_sigma_wight(h):
    
    
    N=len(h)-1
    
    mu = (sum(hi for hi in h))/N

    sigma  = math.sqrt((sum((mu - hi)**2 for hi in h))/(N - 1))
    
    # sigma = math.sqrt(variance)
    
    return [mu, sigma]

    
def stateGeneration():
    return [[1,2,3,4],
            [1,2,3,4,5],
            [1,2,3,4,5,6],
            [1,2,3,4,5,6,7],
            [1,2,3,4,5,6,7,8],
            [1,2,3,4,5,6,7,8,9]]

#[1, 2, 3],[1,2,3,4],[1,2,3,4,5],[1,2,3,4,5,6],[1,2,3,4,5,6,7],[1,2,3,4,5,6,7,8],[1,2,3,4,5,6,7,8,9]