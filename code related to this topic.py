#1. Introduction to Link Prediction
Link Prediction is a technique used in graph theory to predict whether two currently unconnected nodes are likely to have a connection in the future.

For example, consider a social network:
- Students are represented as nodes.
- Friendships are represented as edges.
- Two students who are not friends may become friends in the future.
- Link Prediction identifies which pairs are most likely to become connected.
Real-world applications:
1. Friend recommendations on Facebook.
2. Product recommendations on shopping websites.
3. Finding possible connections in social networks.
4. Predicting relationships in biological networks.
5. Recommendation systems.
#2. Important Graph Theory Concepts
Your assignment uses an undirected graph.








k4y0x13.github.io


Concept	Meaning
Graph	Collection of nodes and edges
Vertex (Node)	Represents a student
Edge	Represents friendship between two students
Degree	Number of connections a node has
Neighbor	A node directly connected to another node
Undirected graph	Connections work in both directions
Weighted edge	An edge having a numerical weight
Nonexistent edge	A connection that does not currently exist

Graph representation
A graph is represented as:
\[
G=(V,E)
\]

Where:
- \(V\) = Set of vertices (students).
- \(E\) = Set of edges (friendships).
Your project dataset:
Parameter	Value
Number of students (nodes)	327
Number of edges	5,818
Maximum possible edges	53,301
Nonexistent edges	47,483

The maximum number of edges in an undirected graph without self-loops is:
\[
\frac{n(n-1)}{2}
\]

For your project:
\[
\frac{327(326)}{2}=53,301
\]

Nonexistent edges:
\[
53,301-5,818=47,483
\]

These are the possible connections that the program tries to predict.
#3. Adjacency List
Your assignment requires storing the graph using an Adjacency List.

An adjacency list stores all the neighboring nodes of each vertex.

Example:








benson-chen.co


Suppose we have these edges:
1 2
1 3
2 3
3 4


The adjacency list becomes:
adj = {    1: [2, 3],    2: [1, 3],    3: [1, 2, 4],    4: [3]}



Notice that the graph is undirected.

If node 1 connects to node 2, node 2 must also connect to node 1.

Why use an adjacency list?
- Requires less memory for sparse graphs.
- Easy to find the neighbors of a node.
- Easy to implement using Python lists.
- Suitable for your assignment.
#4. Jaccard Coefficient (JC)
Jaccard Coefficient is a similarity measure used to find how similar two nodes are based on their common neighbors.

Formula:
\[
JC(u,v)=
\frac{|N(u)\cap N(v)|}
{|N(u)\cup N(v)|}
\]

Where:
- \(N(u)\) = Neighbors of node u.
- \(N(v)\) = Neighbors of node v.
- \(\cap\) = Intersection (common neighbors).
- \(\cup\) = Union (all unique neighbors).
Example
Suppose:
Node A = {1, 2, 3, 4}
Node B = {2, 3, 4, 5}


Common neighbors:
\[
A\cap B=\{2,3,4\}
\]

Number of common neighbors = 3.

All unique neighbors:
\[
A\cup B=\{1,2,3,4,5\}
\]

Number of unique neighbors = 5.

Therefore:
\[
JC(A,B)=\frac{3}{5}=0.6
\]

JC Score = 0.6
Interpretation:
- Score close to 1: More similar neighbors.
- Score close to 0: Fewer common neighbors.
- Higher score means a stronger prediction.
Python code for Jaccard Coefficient
def jaccard_coefficient(u, v):    neighbors_u = set(adj[u])    neighbors_v = set(adj[v])    intersection = neighbors_u.intersection(neighbors_v)    union = neighbors_u.union(neighbors_v)    if len(union) == 0:        return 0.0    return len(intersection) / len(union)



Explanation:
1. Get the neighbors of node u.
2. Get the neighbors of node v.
3. Find their common neighbors using intersection().
4. Find all unique neighbors using union().
5. Divide the intersection size by the union size.
6. Return the similarity score.
#5. Katz Score (KS)
Katz Score is another link prediction technique.

It predicts possible connections by counting the different walks between two nodes.

Unlike Jaccard, which considers common neighbors, Katz considers longer connections too.

Formula:
\[
KS_{\beta}(u,v)=
\sum_{l=2}^{6}\beta^l
\left|\text{Paths}^{l}_{u,v}\right|
\]

Where:
- \(u,v\) = Two nodes.
- \(\beta\) = Attenuation factor.
- \(l\) = Length of the path.
- \(\text{Paths}^{l}_{u,v}\) = Number of walks of length l between the nodes.
Your assignment specifies:
\[
\beta=0.1
\]

\[
l=2,3,4,5,6
\]

Understanding Katz Score
Suppose two nodes have:
- 3 walks of length 2.
- 2 walks of length 3.
Their partial Katz score is:
\[
KS=(0.1)^2(3)+(0.1)^3(2)
\]

\[
=0.03+0.002
\]

\[
KS=0.032
\]

The program also adds the contributions from lengths 4, 5 and 6.

Important points:
- Shorter walks receive greater weight.
- Longer walks receive smaller weight.
- Higher Katz scores indicate stronger predicted connections.
Python code for Katz Score
Your project uses Dynamic Programming to calculate Katz scores.
BETA = 0.1
MAX_PATH_LENGTH = 6

def calculate_katz_scores():

    katz_scores = {}

    for source in range(1, N + 1):

        dp = [0] * (N + 1)

        dp[source] = 1

        scores = [0.0] * (N + 1)

        for length in range(1, MAX_PATH_LENGTH + 1):

            new_dp = [0] * (N + 1)

            for node in range(1, N + 1):

                if dp[node] == 0:
                    continue

                for neighbor in adj[node]:
                    new_dp[neighbor] += dp[node]

            dp = new_dp

            if length >= 2:

                beta_power = BETA ** length

                for target in range(1, N + 1):

                    if target != source:

                        scores[target] += (
                            beta_power * dp[target]
                        )

        for target in range(source + 1, N + 1):

            if (source, target) not in edges:

                katz_scores[(source, target)] = scores[target]

    return katz_scores
Explanation:
1. Select a source node.
2. Initialize an array called dp.
3. Set the source node value to 1.
4. Calculate walks of length 1 to 6.
5. Extend existing walks using the adjacency list.
6. Multiply the number of walks by the corresponding power of beta.
7. Add the result to the Katz score.
8. Store scores for nonexistent edges.
9. Return the scores.
One important distinction: your dynamic programming code counts walks, which can revisit nodes. The assignment describes these as paths; in your viva, explain that your implementation counts walks of exact lengths.
#6. Breadth-First Search (BFS)
BFS stands for Breadth-First Search.

It is a graph traversal algorithm that explores neighboring nodes level by level.








learngraphtheory.org


For example:
- Level 0: Starting node.
- Level 1: Direct neighbors.
- Level 2: Neighbors of the previous level.
- Level 3: Next level of connections.
Why is BFS relevant to your project?

Your assignment suggests BFS for calculating the number of paths of different lengths between nodes.

Your submitted Python implementation uses a related dynamic programming approach instead of directly calling a BFS function.
#7. Dynamic Programming
Dynamic Programming (DP) is a technique that solves a problem by breaking it into smaller subproblems and storing intermediate results.

In your Katz implementation:
dp = [0] * (N + 1)dp[source] = 1



Here:
- dp stores the number of walks from the source node.
- dp[source] = 1 represents the starting point.
The following statement extends the walks:
new_dp[neighbor] += dp[node]



It means that the number of ways to reach the current node is added to each of its neighbors.

This process repeats until the maximum walk length of 6 is reached.
#8. Sorting and Selecting Top K Edges
After calculating scores for all nonexistent edges, your program sorts them.
jc_scores.sort(    key=lambda x: (-x[2], x[0], x[1]))



For Katz:
katz_results.sort(    key=lambda x: (-x[2], x[0], x[1]))



What does this mean?

Each entry contains:
(node1, node2, score)



- x[0] = First node.
- x[1] = Second node.
- x[2] = Score.
- -x[2] = Sort scores in descending order.
The node numbers are used to break ties consistently.
Selecting K edges
K = int(input("Enter the value of K: "))if K < 0:    K = 0K = min(K, len(nonedges))top_jc = jc_scores[:K]top_katz = katz_results[:K]



If the user enters 12, the program selects the top 12 edges from both algorithms.
#9. File Handling
Your assignment requires two output files:
1. Jaccard.txt
2. Katz.txt
Example:
with open("Jaccard.txt", "w") as file:    file.write("Node1 Node2 Score\n")    for u, v, score in top_jc:        file.write(            "{} {} {:.10f}\n".format(u, v, score)        )



For Katz:
with open("Katz.txt", "w") as file:    file.write("Node1 Node2 Score\n")    for u, v, score in top_katz:        file.write(            "{} {} {:.10f}\n".format(u, v, score)        )



Important Python concepts:
Function	Purpose
open()	Opens a file
"r"	Read mode
"w"	Write mode
write()	Writes data into a file
format()	Formats output
close()	Closes a file (automatically handled by with)

#10. Understanding Your Project Output
You uploaded the output files containing the top 12 predicted edges.
Jaccard output
From your uploaded Jaccard.txt
Node 1	Node 2	JC Score
276	291	0.666667
136	269	0.652174
269	280	0.645833
26	318	0.621622
28	97	0.613636

The highest score is approximately 0.667 for nodes 276 and 291. This indicates high neighbor similarity.
Katz output
From your uploaded Katz.txt
Node 1	Node 2	Katz Score
285	303	95.318235
17	94	91.740349
107	122	91.173201
150	303	89.103061
258	293	85.427657

The highest Katz score is approximately 95.318 for nodes 285 and 303.
Difference between Jaccard and Katz
Jaccard Coefficient	Katz Score
Uses common neighbors	Uses walks of different lengths
Measures neighborhood similarity	Measures indirect connectivity
Uses intersection and union	Uses walk counts
Score is between 0 and 1	Score is not restricted to 0 and 1
Simpler calculation	More computationally expensive

Remember: The two methods can predict different pairs because they measure different types of connectivity.

#11. Important Python concepts used in your code
Python concept	Usage in project
List	Stores adjacency lists
Set	Removes duplicate neighbors and stores unique edges
Dictionary	Stores Katz scores
Function	Separates calculations into reusable blocks
for loop	Iterates through nodes and edges
if condition	Checks whether an edge exists
range()	Generates node numbers
intersection()	Finds common neighbors
union()	Finds all unique neighbors
sort()	Sorts predicted edges
lambda	Defines the sorting key
File handling	Creates output files
Dynamic Programming	Calculates walks for Katz
#Important code for graph construction
This is the first part of your program. Understand it carefully because exam questions may ask you to modify it.
N = 327

adj = [[] for _ in range(N + 1)]
edges = set()

with open("contact-high-school-proj-graph.txt", "r") as file:

    for line in file:

        parts = line.split()

        if len(parts) < 2:
            continue

        u = int(parts[0])
        v = int(parts[1])

        if u == v:
            continue

        adj[u].append(v)
        adj[v].append(u)

        edges.add((min(u, v), max(u, v)))
        #mportant statements to remember:
- adj creates an adjacency list.
- edges stores existing edges.
- split() separates values in each line.
- int() converts strings into integers.
- continue skips the current iteration.
- min() and max() normalize an undirected edge.
Finding nonexistent edges
nonedges = []for u in range(1, N + 1):    for v in range(u + 1, N + 1):        if (u, v) not in edges:            nonedges.append((u, v))



This checks every possible pair and stores only the edges that do not exist.
