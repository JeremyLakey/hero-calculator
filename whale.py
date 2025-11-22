import random






def roll(own, pool):
    t = random.choice(pool)

    if t in own:
        own[t] += 1
        return False
    else:
        own[t] = 1
        return True


def whale_game(startTotal, endTotal, startOwn, resourcePerRelease):

        pool = [x for x in range(startTotal)]
        poolSize = startTotal
        own = {}
        for x in range(startOwn):
            own[x] = 1

        pays = 0

        totalPulls = 0

        resourcesLeft = resourcePerRelease

        while poolSize <= endTotal:


            while len(own) < poolSize:
                resourcesLeft -= 200
                if resourcesLeft < 0:
                    resourcesLeft += 200
                    pays += 1
                if not roll(own, pool):
                    resourcesLeft += 60
                totalPulls += 1

            resourcesLeft += resourcePerRelease

            pool.append(poolSize)
            poolSize += 1
        return totalPulls, pays




pullTotals = []
payTotals = []

for _ in range(10000):
    pulls, pays = whale_game(3, 15, 0, 300)
    pullTotals.append(pulls)
    payTotals.append(pays)

print(sum(payTotals) / 10000)

print((sum(payTotals) / 10000) * 5)