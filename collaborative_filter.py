#!/usr/bin/env python3
"""Collaborative Filtering — zero-dep."""
import math

def cosine_sim(a,b):
    common=[k for k in a if k in b]
    if not common: return 0
    dot=sum(a[k]*b[k] for k in common)
    na=math.sqrt(sum(a[k]**2 for k in common))
    nb=math.sqrt(sum(b[k]**2 for k in common))
    return dot/(na*nb) if na*nb>0 else 0

def predict_user_based(ratings, user, item, k=3):
    if item in ratings.get(user,{}): return ratings[user][item]
    sims=[]
    for other in ratings:
        if other==user or item not in ratings[other]: continue
        s=cosine_sim(ratings[user],ratings[other])
        if s>0: sims.append((s,other))
    sims.sort(reverse=True); top=sims[:k]
    if not top: return 0
    num=sum(s*ratings[u][item] for s,u in top)
    den=sum(abs(s) for s,_ in top)
    return num/den if den>0 else 0

if __name__=="__main__":
    ratings={"Alice":{"A":5,"B":3,"C":4,"D":4},"Bob":{"A":3,"B":1,"C":2,"D":3,"E":3},
             "Carol":{"A":4,"B":3,"C":4,"D":3,"E":5},"Dave":{"A":3,"B":3,"C":1,"D":5,"E":4}}
    print("Predictions for Alice:")
    for item in ["E"]:
        p=predict_user_based(ratings,"Alice",item,k=3)
        print(f"  Item {item}: {p:.2f}")
    print("\nAll predictions for Alice (unrated items):")
    for item in "ABCDE":
        if item not in ratings["Alice"]:
            p=predict_user_based(ratings,"Alice",item)
            print(f"  Item {item}: {p:.2f}")
