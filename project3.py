# Link Prediction using Jaccard Coefficient and Katz Score
# No graph libraries are used.

N = 327
BETA = 0.1
MAX_PATH_LENGTH = 6

INPUT_FILE = "contact-high-school-proj-graph.txt"
JC_OUTPUT_FILE = "Jaccard.txt"
KATZ_OUTPUT_FILE = "Katz.txt"


# --------------------------------------------------
# Part 1: Read graph and construct adjacency lists
# --------------------------------------------------

adj = [[] for _ in range(N + 1)]
edges = set()

with open(INPUT_FILE, "r") as file:
    for line in file:
        parts = line.split()

        if len(parts) < 2:
            continue

        u = int(parts[0])
        v = int(parts[1])

        # Ignore self-loops
        if u == v:
            continue

        # Store undirected edge
        adj[u].append(v)
        adj[v].append(u)

        # Store edge in normalized form
        edges.add((min(u, v), max(u, v)))


# Remove duplicate neighbors, if any
for u in range(1, N + 1):
    adj[u] = list(set(adj[u]))


# --------------------------------------------------
# Find all nonexistent edges (nonedges)
# --------------------------------------------------

nonedges = []

for u in range(1, N + 1):
    for v in range(u + 1, N + 1):

        if (u, v) not in edges:
            nonedges.append((u, v))


print("Number of nodes:", N)
print("Number of edges:", len(edges))
print("Number of nonexistent edges:", len(nonedges))


# --------------------------------------------------
# Part 2: Jaccard Coefficient
#
# JC(u,v) = |N(u) intersection N(v)|
#           -------------------------
#           |N(u) union N(v)|
# --------------------------------------------------

def jaccard_coefficient(u, v):

    neighbors_u = set(adj[u])
    neighbors_v = set(adj[v])

    intersection = neighbors_u.intersection(neighbors_v)
    union = neighbors_u.union(neighbors_v)

    if len(union) == 0:
        return 0.0

    return len(intersection) / len(union)


# Calculate JC for all nonexistent edges
jc_scores = []

for u, v in nonedges:
    score = jaccard_coefficient(u, v)
    jc_scores.append((u, v, score))


# Sort by non-increasing score
jc_scores.sort(key=lambda x: (-x[2], x[0], x[1]))


# --------------------------------------------------
# Part 3: Katz Score
#
# Katz(u,v) = sum(beta^l * number_of_walks(u,v,l))
#
# l = 2, 3, 4, 5, 6
# beta = 0.1
#
# Dynamic programming is used to count walks of
# exactly length l.
# --------------------------------------------------

def calculate_katz_scores():

    katz_scores = {}

    # Compute scores for each source node
    for source in range(1, N + 1):

        # dp[node] = number of walks of current length
        # from source to node
        dp = [0] * (N + 1)

        # Length 0: source to itself
        dp[source] = 1

        # Accumulated Katz score for this source
        scores = [0.0] * (N + 1)

        # Calculate walks of length 1 through 6
        for length in range(1, MAX_PATH_LENGTH + 1):

            new_dp = [0] * (N + 1)

            # Extend all walks by one edge
            for node in range(1, N + 1):

                if dp[node] == 0:
                    continue

                for neighbor in adj[node]:
                    new_dp[neighbor] += dp[node]

            dp = new_dp

            # Katz only uses lengths 2 through 6
            if length >= 2:

                beta_power = BETA ** length

                for target in range(1, N + 1):
                    if target != source:
                        scores[target] += beta_power * dp[target]

        # Store scores only for nonexistent edges
        for target in range(source + 1, N + 1):

            if (source, target) not in edges:
                katz_scores[(source, target)] = scores[target]

    return katz_scores


print("Calculating Katz scores...")

katz_scores = calculate_katz_scores()


# Convert dictionary to list
katz_results = []

for (u, v), score in katz_scores.items():
    katz_results.append((u, v, score))


# Sort by non-increasing score
katz_results.sort(key=lambda x: (-x[2], x[0], x[1]))


# --------------------------------------------------
# Part 4: Select top K edges
# --------------------------------------------------

K = int(input("Enter the value of K (top edges): "))

if K < 0:
    K = 0

K = min(K, len(nonedges))

top_jc = jc_scores[:K]
top_katz = katz_results[:K]


# --------------------------------------------------
# Part 5: Write Jaccard.txt
# --------------------------------------------------

with open(JC_OUTPUT_FILE, "w") as file:

    file.write("Top {} edges using Jaccard Coefficient\n".format(K))
    file.write("Node1 Node2 Score\n")

    for u, v, score in top_jc:
        file.write("{} {} {:.10f}\n".format(u, v, score))


# --------------------------------------------------
# Part 6: Write Katz.txt
# --------------------------------------------------

with open(KATZ_OUTPUT_FILE, "w") as file:

    file.write("Top {} edges using Katz Score\n".format(K))
    file.write("Node1 Node2 Score\n")

    for u, v, score in top_katz:
        file.write("{} {} {:.10f}\n".format(u, v, score))


# --------------------------------------------------
# Part 7: Display results
# --------------------------------------------------

print("\nTop {} edges using Jaccard Coefficient:".format(K))

for u, v, score in top_jc:
    print(u, v, score)


print("\nTop {} edges using Katz Score:".format(K))

for u, v, score in top_katz:
    print(u, v, score)


print("\nFiles generated successfully:")
print(JC_OUTPUT_FILE)
print(KATZ_OUTPUT_FILE)
