import random






def roll(own, pool):
    t = random.choice(pool)

    if t in own:
        own[t] += 1
        return False
    else:
        own[t] = 1
        return True


def game(startTotal, endTotal, startOwn, resourcePerRelease):

        pool = [x for x in range(startTotal)]
        poolSize = startTotal
        own = {}
        for x in range(startOwn):
            own[x] = 1

        totalPulls = 0

        resourcesLeft = resourcePerRelease

        while poolSize <= endTotal:


            while resourcesLeft >= 200:
                resourcesLeft -= 200
                if not roll(own, pool):
                    resourcesLeft += 60
                totalPulls += 1
            resourcesLeft += resourcePerRelease

            pool.append(poolSize)
            poolSize += 1
        return len(own), totalPulls




ownCount = []

for _ in range(10000):
    owns, pulls = game(3, 15, 0, 300)
    ownCount.append(owns)


print(min(ownCount))
print(sum(ownCount) / 10000)
print(max(ownCount))