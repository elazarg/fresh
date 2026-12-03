import edu.princeton.cs.algs4.*;
import java.lang.reflect.Method;
import java.util.*;

public class Checks {
    static int pass, compares, slots, phases, decreases, built, dequeues, claims, visits;
    static final int[] byPass = new int[9];
    static long mass, totalMass;
    static final int[] passDistribution = new int[8];
    static int permutations;
    static Method quick;

    static void require(boolean property) {
        if (!property) throw new AssertionError();
    }

    // Determine the last run in sorted output from the original halves' origin labels.
    static int mergeCost(Integer[] a, int start, int end) {
        if (end - start <= 1) return 0;
        int middle = start + (end - start + 1) / 2;
        int largestLeft = Collections.max(Arrays.asList(a).subList(start, middle));
        int largestRight = Collections.max(Arrays.asList(a).subList(middle, end));
        int smallerMaximum = Math.min(largestLeft, largestRight);
        int comparisons = 0;
        for (int i = start; i < end; i++) if (a[i] <= smallerMaximum) comparisons++;
        return comparisons + mergeCost(a, start, middle) + mergeCost(a, middle, end);
    }

    static void checkSorts(Integer[] a) throws Exception {
        int[] expected = new int[9];
        int depth = 0;
        for (int i = 0; i < a.length; i++) {
            int smaller = 0;
            for (int j = i + 1; j < a.length; j++) if (a[j] < a[i]) smaller++;
            for (int p = 1; p <= smaller; p++) expected[p]++;
            depth = Math.max(depth, smaller);
        }
        compares = pass = 0;
        Arrays.fill(byPass, 0);
        Bubble.sort(a.clone());
        int predicted = 0;
        for (int p = 1; p <= Math.min(a.length, depth + 1); p++) predicted += a.length - p;
        require(Arrays.equals(byPass, expected) && compares == predicted);
        passDistribution[depth]++;
        compares = 0;
        Merge.sort(a.clone());
        require(compares == mergeCost(a, 0, a.length));
        // Enumerate every equally likely post-shuffle order exactly once.
        mass = 0;
        quick.invoke(null, a.clone(), 0, a.length - 1);
        totalMass += mass;
        permutations++;
    }

    static void permute(Integer[] a, int i) throws Exception {
        if (i == a.length) {
            checkSorts(a);
            return;
        }
        for (int j = i; j < a.length; j++) {
            Collections.swap(Arrays.asList(a), i, j);
            permute(a, i + 1);
            Collections.swap(Arrays.asList(a), i, j);
        }
    }

    static class Counted implements Comparable<Counted> {
        final int value;
        Counted(int value) { this.value = value; }
        public int compareTo(Counted other) {
            compares++;
            return Integer.compare(value, other.value);
        }
    }

    static void queueAndPrim() {
        BruteIndexMinPQ<Counted> pq = new BruteIndexMinPQ<>(64);
        for (int i : new int[]{3, 25, 63}) pq.insert(i, new Counted(-i));
        slots = compares = 0;
        require(pq.minIndex() == 63 && slots == 64 && compares == 2);
        System.out.println("Array min scan: 64 slots, 2 key comparisons");
        for (boolean reverse : new boolean[]{false, true}) {
            EdgeWeightedGraph g = new EdgeWeightedGraph(2);
            // Graph prepends each newly inserted edge to its adjacency list.
            for (int i = 1; i <= 8; i++) g.addEdge(new Edge(0, 1, reverse ? i : 9-i));
            decreases = 0;
            require(new PrimMST(g).weight() == 1);
            require(decreases == (reverse ? 7 : 0));
        }
        System.out.println("Prim on the same 8 parallel edges: 0 and 7 decreases");
    }

    static Graph rings(int... lengths) {
        int n = Arrays.stream(lengths).sum();
        Graph graph = new Graph(n);
        int base = 0;
        for (int length : lengths) {
            for (int i = 0; i < length; i++)
                graph.addEdge(base + i, base + (i + 1) % length);
            base += length;
        }
        return graph;
    }

    static void graphTests() {
        for (int k = 1; k <= 10; k++) {
            int[] lengths = new int[k];
            Arrays.fill(lengths, 4);
            phases = 0;
            require(new HopcroftKarp(rings(lengths)).size() == 2*k && phases == 1);
        }
        System.out.println("Hopcroft-Karp: 1 successful phase for each of 1..10 disjoint squares");
        for (int[] lengths : new int[][]{{6}, {3, 3}}) {
            built = dequeues = claims = 0;
            boolean success = new EulerianCycle(rings(lengths)).hasEulerianCycle();
            require(success == (lengths.length == 1) && built == 12);
            require(claims == lengths[0] && dequeues == 2*claims);
        }
        System.out.println("Euler tour: 12 incidences built in both graphs; 12 and 6 dequeued");
        for (int n = 1; n <= 32; n++) {
            Graph g = new Graph(n);
            for (int i = 1; i < n; i++) g.addEdge(i - 1, i);
            visits = 0;
            require(!new Cycle(g).hasCycle() && visits == 6*(n-1));
        }
        // All graphs on four labeled vertices with optional loops and no repeated edge.
        // Query each history by stopping or adding one edge (possibly a parallel copy).
        Set<String> signatures = new HashSet<>();
        List<int[]> edges = new ArrayList<>();
        for (int v = 0; v < 4; v++) for (int w = v; w < 4; w++) edges.add(new int[]{v,w});
        for (int mask = 0; mask < (1 << edges.size()); mask++) {
            Graph g = new Graph(4);
            for (int i = 0; i < edges.size(); i++) if ((mask & (1 << i)) != 0)
                g.addEdge(edges.get(i)[0], edges.get(i)[1]);
            StringBuilder signature = new StringBuilder();
            signature.append(new Cycle(g).hasCycle());
            for (int[] edge : edges) {
                Graph extended = new Graph(g);
                extended.addEdge(edge[0], edge[1]);
                signature.append(new Cycle(extended).hasCycle());
            }
            signatures.add(signature.toString());
        }
        require(signatures.size() == 16);
        System.out.println("Cycle: 6E visits on paths; 16 distinguishable cycle-decision states on 4 vertices");
    }

    // On four vertices, construct a full-support graph for every feasible
    // combination of component partition and odd-degree set.
    static List<List<int[]>> eulerHistories() {
        List<List<int[]>> histories = new ArrayList<>();
        for (int code = 0; code < 256; code++) {
            int[] block = new int[4];
            int largest = -1;
            boolean canonical = true;
            for (int v = 0; v < 4; v++) {
                block[v] = (code >> (2*v)) & 3;
                if (block[v] > largest+1) canonical = false;
                largest = Math.max(largest, block[v]);
            }
            if (!canonical) continue;
            for (int odd = 0; odd < 16; odd++) {
                List<int[]> edges = new ArrayList<>();
                boolean feasible = true;
                for (int b = 0; b <= largest; b++) {
                    int root = -1, pending = -1;
                    for (int v = 0; v < 4; v++) if (block[v] == b) {
                        if (root == -1) {
                            root = v;
                            edges.add(new int[]{v,v});
                        } else {
                            edges.add(new int[]{root,v});
                            edges.add(new int[]{root,v});
                        }
                        if ((odd & (1 << v)) != 0) {
                            if (pending == -1) pending = v;
                            else {
                                edges.add(new int[]{pending,v});
                                pending = -1;
                            }
                        }
                    }
                    if (pending != -1) feasible = false;
                }
                if (feasible) histories.add(edges);
            }
        }
        return histories;
    }

    static boolean eulerDecision(Graph g) {
        if (g.E() == 0) return false;
        CC cc = new CC(g);
        int component = -1;
        for (int v = 0; v < g.V(); v++) {
            if (g.degree(v) == 0) continue;
            if (g.degree(v) % 2 != 0) return false;
            if (component != -1 && cc.id(v) != component) return false;
            component = cc.id(v);
        }
        return true;
    }

    static void eulerStates() {
        var full = eulerHistories();
        require(full.size() == 49);
        List<List<int[]>> histories = new ArrayList<>();
        for (var history : full) {
            int singletons = 15;
            for (int[] edge : history) if (edge[0] != edge[1])
                singletons &= ~((1 << edge[0]) | (1 << edge[1]));
            for (int removed = 0; removed < 16; removed++) {
                if ((removed & ~singletons) != 0) continue;
                List<int[]> kept = new ArrayList<>();
                for (int[] edge : history) if ((removed & (1 << edge[0])) == 0) kept.add(edge);
                histories.add(kept);
            }
        }
        Set<String> signatures = new HashSet<>();
        int wrongDecisions = 0;
        for (var history : histories) {
            StringBuilder signature = new StringBuilder();
            for (var continuation : histories) {
                Graph g = new Graph(4);
                for (int[] edge : history) g.addEdge(edge[0], edge[1]);
                for (int[] edge : continuation) g.addEdge(edge[0], edge[1]);
                var tour = new EulerianCycle(g);
                boolean expected = eulerDecision(g);
                boolean nonemptyWitness = tour.cycle() != null && tour.cycle().iterator().hasNext();
                require(nonemptyWitness == expected);
                if (tour.hasEulerianCycle() != expected) wrongDecisions++;
                signature.append(expected ? '1' : '0');
            }
            signatures.add(signature.toString());
        }
        require(histories.size() == 116 && signatures.size() == 116);
        Graph oneEdge = new Graph(2);
        oneEdge.addEdge(0, 1);
        var bad = new EulerianCycle(oneEdge);
        require(bad.hasEulerianCycle() && !bad.cycle().iterator().hasNext());
        System.out.println("Euler tour: 116 distinct decision states on 4 vertices (13456 completion tests)");
        System.out.println("Public Eulerian predicate gave " + wrongDecisions + " incorrect answers on these tests; also returns true for one edge");
    }

    public static void main(String[] args) throws Exception {
        quick = Quick.class.getDeclaredMethod("sort", Comparable[].class, int.class, int.class);
        quick.setAccessible(true);
        permute(new Integer[]{1,2,3,4,5,6,7,8}, 0);
        int factorial = 1, cumulative = 0;
        for (int d = 0; d < 8; d++) {
            cumulative += passDistribution[d];
            factorial *= d+1;
            require(cumulative == factorial * (int)Math.pow(d+1, 7-d));
        }
        require(permutations == 40320 && totalMass == 682272);
        System.out.printf("%d permutations: bubble pass profiles, merge comparisons, quicksort total pivot-descendant pairs %d%n", permutations, totalMass);
        queueAndPrim();
        graphTests();
        eulerStates();
    }
}
