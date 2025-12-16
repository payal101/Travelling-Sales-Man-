import math
import matplotlib.pyplot as plt
def tsp_held_karp(dist):
    n=len(dist)
    INF=float("inf")

    dp=[[INF]*n for  _ in range (1<<n)]
    parent=[[-1]*n for _ in range(1<<n)]
    dp[1][0]=0#Base city 0

    for mask in range(1<<n):
        for i in range(n):
            if not (mask&(1<<i)):
                continue
            prev_mask =mask^(1<<i)
            if prev_mask==0 and i==0:
                continue
            for j in range(n):
                if prev_mask & (1<<j):
                   if dp[mask][i]>dp[prev_mask][j]+dist[j][i]:
                       dp[mask][i]=dp[prev_mask][j]+dist[j][i]
                       parent[mask][i]=j
                        
    full_mask=(1<<n)-1
    
    ans=INF 
    last_city=-1
    for i in range(1,n):
        if ans>dp[full_mask][i]+dist[i][0]:
            ans=dp[full_mask][i]+dist[i][0]
            last_city=i
    path=[0]
    mask=full_mask
    while last_city!=-1:
        path.append(last_city)
        temp=parent[mask][last_city]
        mask^=(1<<last_city)
        last_city=temp
    path=path[::-1]
    return ans,path 

if __name__ == "__main__":
    dist=[
        [0,10,15,20],
        [10,0,35,25],
        [15,35,0,30],
        [20,25,30,0]
    ]

    coords=[(0,0),(1,5),(5,2),(6,6)]
    result,tour=tsp_held_karp(dist)
    
    print("Minimum distance",result)
    print("Optimal Tour",tour)

    plt.figure(figsize=(6,6))
    for i,(x,y) in enumerate(coords):
        plt.scatter(x,y,color='red')
        plt.text(x+0.1,y+0.1,f'City {i}',fontsize=12)
    for i in range(len(tour)-1):
        x0,y0= coords[tour[i]]
        x1,y1=coords[tour[i+1]]
        plt.plot([x0,x1],[y0,y1],'b-',linewidth=2)

    x0,y0=coords[tour[-1]]
    x1,y1=coords[tour[0]]
    plt.plot([x0,x1],[y0,y1],'b-',linewidth=2)

    plt.title('TSP Optimal Tour')
    plt.grid(True)
    plt.show()


