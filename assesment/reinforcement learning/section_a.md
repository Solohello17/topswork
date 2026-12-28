# Section A: Concept Application

## S1. Why RL for the dispatch system?

In traditional programming we write fixed rules, such as "give the order to the nearest rider". Traffic,
weather and demand keep changing, so fixed rules cannot cover every case and do not improve on their own.

The key feature of RL is **learning from rewards through trial and error**. The agent makes a dispatch
decision, sees the outcome (on time or late, customer rating) and gets a reward. It slowly prefers the
decisions that give more reward. It does not need anyone to say what the correct choice was.

## S2. Supervised learning vs RL for recommendations

| Supervised learning | Reinforcement Learning |
|---|---|
| Learns from past orders with known answers | Learns from the response to its own suggestions |
| Predicts what the customer is likely to order | Chooses what to suggest to get the most long-term reward |
| Stays the same until it is retrained | Keeps updating from new feedback |
| Does not try new things by itself | Explores new restaurants and exploits known favourites |

The basic difference is that supervised learning is told the correct answer, while RL only gets a reward
for the action it took. This **feedback loop with exploration** is why RL suits a system that should keep
improving. A supervised model can also be retrained regularly, so RL is worth it only if the extra
complexity pays off.

## S3. RL vs unsupervised learning for delivery zones

Clustering finds patterns, for example grouping order locations into areas. It takes no action and gets
no feedback, so it does not know whether a zone plan actually worked.

RL chooses a zone assignment, observes the result (delivery time, late orders) and uses the reward to
choose better next time. Unsupervised learning **describes the data**, while RL **makes decisions and
learns from their results**. The two can be combined: clusters can define the zones and RL can assign
riders to them.

## S4. Components of the dispatch system

- **Agent:** the dispatch system that assigns riders.
- **Environment:** riders, orders, restaurants, customers, traffic and weather.
- **State:** rider locations and availability, pending orders, time of day.
- **Actions:** assign the order to a particular rider, or hold it for a short time.
- **Reward:** positive for a completed delivery, more if on time and well rated; negative for delay,
  long rider waiting time, long empty travel and cancellation.

**Avoiding shortcuts:** if only speed is rewarded, the agent may pick only short, easy orders or push
riders to drive unsafely. If only the number of deliveries is rewarded, it may ignore far customers.
So the reward is given when the order is actually delivered, counts delay from the time the order was
**placed**, penalises rejected or cancelled orders and gives no bonus for unsafe speed.

## S5. The learning principle, compared with game AI

A chess agent looks at the board (state), makes a move (action) and finally wins or loses (reward). After
many games it learns which moves lead to winning.

Dispatch follows the same loop:

| Chess | Food delivery |
|---|---|
| Board position | Riders, orders and traffic |
| Move | Assigning a rider |
| Win or loss | On-time delivery and rating |
| One game | One shift or one day |

In both, one decision affects later ones. Sending a rider far away now means the rider is not free for the
next nearby order. The difference is that real life is less predictable and mistakes cost money, so the
agent is usually first trained in a simulator or on past data.

## S6. RL in recommendation systems

- **YouTube** has published research on using an RL method (REINFORCE) to recommend videos with
  long-term user satisfaction in mind.
- **Netflix** has described using contextual bandits, a simple form of RL, to choose which artwork to
  show each user for a title.

A model trained once on old data keeps suggesting what the customer liked before. An RL system gets
feedback from every order, click or skip. If a customer moves from fast food to healthy meals, the rewards
for the old suggestions fall, and the system shifts to the new choice. Exploration also helps it find
foods the customer has not tried.
