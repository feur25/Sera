package io.github.feur25.seraplot;

import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.util.List;
import org.junit.jupiter.api.Test;

public final class ChartTest {

    @Test
    void versionIsReported() {
        assertFalse(Api.version().isEmpty());
    }

    @Test
    void chartVariantsAreListed() {
        assertFalse(Api.chartVariants().isEmpty());
    }

    @Test
    void buildAndStyleBarChart() {
        try (Chart chart = Api.call("bar", "{\"title\":\"demo\",\"labels\":[\"Q1\",\"Q2\"],\"values\":[1,2]}")) {
            assertTrue(chart.getHtml().length() > 0);
            chart.call("grid_x");
            assertTrue(chart.getHtml().contains("<"));
        }
    }

    @Test
    void unknownMethodThrows() {
        try (Chart chart = Api.call("bar", "{\"title\":\"demo\",\"labels\":[\"Q1\"],\"values\":[1]}")) {
            assertThrows(IllegalStateException.class, () -> chart.call("not_a_real_method_xyz"));
        }
    }

    @Test
    void jsonRoundTrips() {
        Object parsed = Json.parse("{\"a\":1,\"b\":[1,2,3],\"c\":\"x\"}");
        assertTrue(parsed instanceof java.util.Map);
        String out = Json.serialize(parsed);
        assertTrue(out.contains("\"a\""));
    }

    @Test
    void pairsParseFromJsonArray() {
        List<Pair<String, String>> pairs = Json.parsePairs("[[\"a\",\"b\"],[\"c\",\"d\"]]");
        assertTrue(pairs.size() == 2);
        assertTrue(pairs.get(0).getFirst().equals("a"));
        assertTrue(pairs.get(0).getSecond().equals("b"));
    }
}
