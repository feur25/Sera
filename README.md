# Sera

Sera is a framework that combines three tools into one ecosystem, providing cross-tool features such as native CPU/GPU optimizations, memory allocation management, chunking systems, alias management, and more.

The main goal of Sera is to be developed entirely in pure Rust, avoiding dependencies on external tools by providing a complete and self-contained ecosystem. The framework is designed with a more development-oriented approach, relying less on long method chains or complex callable patterns.

Sera gives developers full freedom to build the way they want: create custom configurations, define their own aliases, extend the framework, and adapt it to their own workflows.

The objective is also to be significantly faster and lighter than existing solutions. Since I am currently developing this project alone and not working on it full-time, I cannot yet provide tools as complete and mature as libraries such as **scikit-learn**, **pandas**, or **matplotlib** in such a short amount of time. However, the long-term goal is to progressively reach similar levels of functionality while maintaining Rust's performance, safety, and efficiency.

Sera was initially created to address my own needs, but it also aims to bring data visualization, machine learning, and dataframe manipulation capabilities to programming languages other than Python. One of the long-term goals is to make Sera available across multiple languages, especially through integrations such as **C#** bindings.

Feel free to open issues, suggest improvements, or discuss the architecture. You can also explore how the code is structured to create your own plots, themes, variants, and extensions.

The ecosystem is designed to remain clean, modular, and easy to contribute to. Contributions are more than welcome!

## Components

Sera is composed of three main tools:

- **SeraPlot** — Data visualization and graph generation.
- **SeraML** — Machine learning tools and algorithms.
- **SeraDFrame** — Dataframe manipulation, analysis, and tabular data processing.

Each component is designed to work independently while also benefiting from shared features provided by the Sera ecosystem.

You are free to explore the source code and contribute to the project.

## Development

More than **90% of the codebase has been written manually**.  
The documentation, however, was greatly assisted by Claude in order to provide a complete and accessible documentation as quickly as possible.

Documentation:
https://feur25.github.io/Sera/introduction.html

## Commit History

Every commit, packed by week, sized by lines changed, colored by insertions vs. deletions — built entirely with SeraPlot's own canvas and bar chart primitives. Refreshed automatically every Monday.

Hover a commit for its details, or an author's mark to rescale the margins to their own activity — this is a real, inline, hoverable SVG, not a picture of one.

<!-- commit-history:start -->
<svg xmlns="http://www.w3.org/2000/svg" width="3748" height="2020">
<defs></defs>
<line x1="306.52" y1="580.00" x2="476.10" y2="580.00" stroke="#5aa9f2" stroke-width="11.56" opacity="0.2250" stroke-linecap="round"/>
<line x1="306.52" y1="580.00" x2="476.10" y2="580.00" stroke="#5aa9f2" stroke-width="3.40" opacity="0.9000" stroke-linecap="round"/>
<line x1="643.90" y1="580.00" x2="855.12" y2="580.00" stroke="#5aa9f2" stroke-width="11.56" opacity="0.2250" stroke-linecap="round"/>
<line x1="643.90" y1="580.00" x2="855.12" y2="580.00" stroke="#5aa9f2" stroke-width="3.40" opacity="0.9000" stroke-linecap="round"/>
<line x1="944.88" y1="580.00" x2="1192.22" y2="580.00" stroke="#5aa9f2" stroke-width="11.56" opacity="0.2250" stroke-linecap="round"/>
<line x1="944.88" y1="580.00" x2="1192.22" y2="580.00" stroke="#5aa9f2" stroke-width="3.40" opacity="0.9000" stroke-linecap="round"/>
<line x1="1287.78" y1="580.00" x2="1535.12" y2="580.00" stroke="#5aa9f2" stroke-width="11.56" opacity="0.2250" stroke-linecap="round"/>
<line x1="1287.78" y1="580.00" x2="1535.12" y2="580.00" stroke="#5aa9f2" stroke-width="3.40" opacity="0.9000" stroke-linecap="round"/>
<line x1="1624.88" y1="580.00" x2="1875.12" y2="580.00" stroke="#5aa9f2" stroke-width="11.56" opacity="0.2250" stroke-linecap="round"/>
<line x1="1624.88" y1="580.00" x2="1875.12" y2="580.00" stroke="#5aa9f2" stroke-width="3.40" opacity="0.9000" stroke-linecap="round"/>
<line x1="1964.88" y1="580.00" x2="2210.41" y2="580.00" stroke="#5aa9f2" stroke-width="11.56" opacity="0.2250" stroke-linecap="round"/>
<line x1="1964.88" y1="580.00" x2="2210.41" y2="580.00" stroke="#5aa9f2" stroke-width="3.40" opacity="0.9000" stroke-linecap="round"/>
<line x1="2309.59" y1="580.00" x2="2555.12" y2="580.00" stroke="#5aa9f2" stroke-width="11.56" opacity="0.2250" stroke-linecap="round"/>
<line x1="2309.59" y1="580.00" x2="2555.12" y2="580.00" stroke="#5aa9f2" stroke-width="3.40" opacity="0.9000" stroke-linecap="round"/>
<line x1="2644.88" y1="580.00" x2="2895.12" y2="580.00" stroke="#5aa9f2" stroke-width="11.56" opacity="0.2250" stroke-linecap="round"/>
<line x1="2644.88" y1="580.00" x2="2895.12" y2="580.00" stroke="#5aa9f2" stroke-width="3.40" opacity="0.9000" stroke-linecap="round"/>
<path d="M 2984.88,580.00 C 2990.21,580.00 3005.93,557.33 3024.88,580.00 C 3043.83,602.67 3126.37,704.67 3127.00,750.00 C 3127.63,795.33 3047.91,897.33 3029.59,920.00 C 3011.27,942.67 2994.92,920.00 2989.59,920.00" fill="none" stroke="#5aa9f2" stroke-width="11.56" opacity="0.1980" stroke-linejoin="round" stroke-linecap="round"/>
<path d="M 2984.88,580.00 C 2990.21,580.00 3005.93,557.33 3024.88,580.00 C 3043.83,602.67 3126.37,704.67 3127.00,750.00 C 3127.63,795.33 3047.91,897.33 3029.59,920.00 C 3011.27,942.67 2994.92,920.00 2989.59,920.00" fill="none" stroke="#5aa9f2" stroke-width="3.40" opacity="0.9000" stroke-linejoin="round" stroke-linecap="round"/>
<line x1="2890.41" y1="920.00" x2="2644.88" y2="920.00" stroke="#5aa9f2" stroke-width="11.56" opacity="0.2250" stroke-linecap="round"/>
<line x1="2890.41" y1="920.00" x2="2644.88" y2="920.00" stroke="#5aa9f2" stroke-width="3.40" opacity="0.9000" stroke-linecap="round"/>
<line x1="2555.12" y1="920.00" x2="2304.88" y2="920.00" stroke="#5aa9f2" stroke-width="11.56" opacity="0.2250" stroke-linecap="round"/>
<line x1="2555.12" y1="920.00" x2="2304.88" y2="920.00" stroke="#5aa9f2" stroke-width="3.40" opacity="0.9000" stroke-linecap="round"/>
<line x1="2215.12" y1="920.00" x2="1999.11" y2="920.00" stroke="#5aa9f2" stroke-width="11.56" opacity="0.2250" stroke-linecap="round"/>
<line x1="2215.12" y1="920.00" x2="1999.11" y2="920.00" stroke="#5aa9f2" stroke-width="3.40" opacity="0.9000" stroke-linecap="round"/>
<line x1="1840.89" y1="920.00" x2="1682.19" y2="920.00" stroke="#5aa9f2" stroke-width="11.56" opacity="0.2250" stroke-linecap="round"/>
<line x1="1840.89" y1="920.00" x2="1682.19" y2="920.00" stroke="#5aa9f2" stroke-width="3.40" opacity="0.9000" stroke-linecap="round"/>
<line x1="1477.81" y1="920.00" x2="1331.58" y2="920.00" stroke="#5aa9f2" stroke-width="11.56" opacity="0.2250" stroke-linecap="round"/>
<line x1="1477.81" y1="920.00" x2="1331.58" y2="920.00" stroke="#5aa9f2" stroke-width="3.40" opacity="0.9000" stroke-linecap="round"/>
<line x1="1148.42" y1="920.00" x2="1014.62" y2="920.00" stroke="#5aa9f2" stroke-width="11.56" opacity="0.2250" stroke-linecap="round"/>
<line x1="1148.42" y1="920.00" x2="1014.62" y2="920.00" stroke="#5aa9f2" stroke-width="3.40" opacity="0.9000" stroke-linecap="round"/>
<line x1="785.38" y1="920.00" x2="641.19" y2="920.00" stroke="#5aa9f2" stroke-width="11.56" opacity="0.2250" stroke-linecap="round"/>
<line x1="785.38" y1="920.00" x2="641.19" y2="920.00" stroke="#5aa9f2" stroke-width="3.40" opacity="0.9000" stroke-linecap="round"/>
<line x1="478.81" y1="920.00" x2="305.87" y2="920.00" stroke="#5aa9f2" stroke-width="11.56" opacity="0.2250" stroke-linecap="round"/>
<line x1="478.81" y1="920.00" x2="305.87" y2="920.00" stroke="#5aa9f2" stroke-width="3.40" opacity="0.9000" stroke-linecap="round"/>
<path d="M 134.13,920.00 C 128.79,920.00 113.80,897.33 94.13,920.00 C 74.46,942.67 -17.67,1044.67 -13.40,1090.00 C -9.13,1135.33 102.23,1237.33 126.17,1260.00 C 150.12,1282.67 160.84,1260.00 166.17,1260.00" fill="none" stroke="#5aa9f2" stroke-width="11.56" opacity="0.1980" stroke-linejoin="round" stroke-linecap="round"/>
<path d="M 134.13,920.00 C 128.79,920.00 113.80,897.33 94.13,920.00 C 74.46,942.67 -17.67,1044.67 -13.40,1090.00 C -9.13,1135.33 102.23,1237.33 126.17,1260.00 C 150.12,1282.67 160.84,1260.00 166.17,1260.00" fill="none" stroke="#5aa9f2" stroke-width="3.40" opacity="0.9000" stroke-linejoin="round" stroke-linecap="round"/>
<line x1="273.83" y1="1260.00" x2="482.32" y2="1260.00" stroke="#5aa9f2" stroke-width="11.56" opacity="0.2250" stroke-linecap="round"/>
<line x1="273.83" y1="1260.00" x2="482.32" y2="1260.00" stroke="#5aa9f2" stroke-width="3.40" opacity="0.9000" stroke-linecap="round"/>
<line x1="637.68" y1="1260.00" x2="836.73" y2="1260.00" stroke="#5aa9f2" stroke-width="11.56" opacity="0.2250" stroke-linecap="round"/>
<line x1="637.68" y1="1260.00" x2="836.73" y2="1260.00" stroke="#5aa9f2" stroke-width="3.40" opacity="0.9000" stroke-linecap="round"/>
<line x1="963.27" y1="1260.00" x2="1195.12" y2="1260.00" stroke="#5aa9f2" stroke-width="11.56" opacity="0.2250" stroke-linecap="round"/>
<line x1="963.27" y1="1260.00" x2="1195.12" y2="1260.00" stroke="#5aa9f2" stroke-width="3.40" opacity="0.9000" stroke-linecap="round"/>
<line x1="1284.88" y1="1260.00" x2="1535.12" y2="1260.00" stroke="#5aa9f2" stroke-width="11.56" opacity="0.2250" stroke-linecap="round"/>
<line x1="1284.88" y1="1260.00" x2="1535.12" y2="1260.00" stroke="#5aa9f2" stroke-width="3.40" opacity="0.9000" stroke-linecap="round"/>
<line x1="1624.88" y1="1260.00" x2="1868.86" y2="1260.00" stroke="#5aa9f2" stroke-width="11.56" opacity="0.2250" stroke-linecap="round"/>
<line x1="1624.88" y1="1260.00" x2="1868.86" y2="1260.00" stroke="#5aa9f2" stroke-width="3.40" opacity="0.9000" stroke-linecap="round"/>
<line x1="1971.14" y1="1260.00" x2="2212.22" y2="1260.00" stroke="#5aa9f2" stroke-width="11.56" opacity="0.2250" stroke-linecap="round"/>
<line x1="1971.14" y1="1260.00" x2="2212.22" y2="1260.00" stroke="#5aa9f2" stroke-width="3.40" opacity="0.9000" stroke-linecap="round"/>
<line x1="2307.78" y1="1260.00" x2="2555.12" y2="1260.00" stroke="#5aa9f2" stroke-width="11.56" opacity="0.2250" stroke-linecap="round"/>
<line x1="2307.78" y1="1260.00" x2="2555.12" y2="1260.00" stroke="#5aa9f2" stroke-width="3.40" opacity="0.9000" stroke-linecap="round"/>
<line x1="2644.88" y1="1260.00" x2="2790.40" y2="1260.00" stroke="#5aa9f2" stroke-width="11.56" opacity="0.2250" stroke-linecap="round"/>
<line x1="2644.88" y1="1260.00" x2="2790.40" y2="1260.00" stroke="#5aa9f2" stroke-width="3.40" opacity="0.9000" stroke-linecap="round"/>
<path d="M 3089.60,1260.00 C 3094.93,1260.00 3104.83,1237.33 3129.60,1260.00 C 3154.37,1282.67 3277.72,1384.67 3275.36,1430.00 C 3273.00,1475.33 3139.05,1577.33 3111.92,1600.00 C 3084.80,1622.67 3077.25,1600.00 3071.92,1600.00" fill="none" stroke="#5aa9f2" stroke-width="11.56" opacity="0.1980" stroke-linejoin="round" stroke-linecap="round"/>
<path d="M 3089.60,1260.00 C 3094.93,1260.00 3104.83,1237.33 3129.60,1260.00 C 3154.37,1282.67 3277.72,1384.67 3275.36,1430.00 C 3273.00,1475.33 3139.05,1577.33 3111.92,1600.00 C 3084.80,1622.67 3077.25,1600.00 3071.92,1600.00" fill="none" stroke="#5aa9f2" stroke-width="3.40" opacity="0.9000" stroke-linejoin="round" stroke-linecap="round"/>
<line x1="2808.08" y1="1600.00" x2="2694.02" y2="1600.00" stroke="#5aa9f2" stroke-width="11.56" opacity="0.2250" stroke-linecap="round"/>
<line x1="2808.08" y1="1600.00" x2="2694.02" y2="1600.00" stroke="#5aa9f2" stroke-width="3.40" opacity="0.9000" stroke-linecap="round"/>
<line x1="2505.98" y1="1600.00" x2="2304.88" y2="1600.00" stroke="#5aa9f2" stroke-width="11.56" opacity="0.2250" stroke-linecap="round"/>
<line x1="2505.98" y1="1600.00" x2="2304.88" y2="1600.00" stroke="#5aa9f2" stroke-width="3.40" opacity="0.9000" stroke-linecap="round"/>
<line x1="2215.12" y1="1600.00" x2="2038.73" y2="1600.00" stroke="#5aa9f2" stroke-width="11.56" opacity="0.2250" stroke-linecap="round"/>
<line x1="2215.12" y1="1600.00" x2="2038.73" y2="1600.00" stroke="#5aa9f2" stroke-width="3.40" opacity="0.9000" stroke-linecap="round"/>
<line x1="1801.27" y1="1600.00" x2="1663.90" y2="1600.00" stroke="#5aa9f2" stroke-width="11.56" opacity="0.2250" stroke-linecap="round"/>
<line x1="1801.27" y1="1600.00" x2="1663.90" y2="1600.00" stroke="#5aa9f2" stroke-width="3.40" opacity="0.9000" stroke-linecap="round"/>
<line x1="1496.10" y1="1600.00" x2="1302.34" y2="1600.00" stroke="#5aa9f2" stroke-width="11.56" opacity="0.2250" stroke-linecap="round"/>
<line x1="1496.10" y1="1600.00" x2="1302.34" y2="1600.00" stroke="#5aa9f2" stroke-width="3.40" opacity="0.9000" stroke-linecap="round"/>

<defs></defs>
<circle cx="220.00" cy="580.00" r="86.52" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.9500"/>
<circle cx="220.00" cy="580.00" r="78.72" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.5500"/>
<line x1="220.00" y1="666.52" x2="220.00" y2="682.52" stroke="#7dd3fc" stroke-width="1.80" opacity="0.7500" stroke-linecap="round"/>
<text x="220.00" y="700.52" font-size="14.00" fill="#475569" opacity="1.0000" font-weight="600" text-anchor="middle" font-family="sans-serif" letter-spacing="0.00">
<tspan x="220.00" dy="0.00">01-12</tspan></text>
<circle cx="560.00" cy="580.00" r="83.90" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.9500"/>
<circle cx="560.00" cy="580.00" r="76.10" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.5500"/>
<line x1="560.00" y1="663.90" x2="560.00" y2="679.90" stroke="#7dd3fc" stroke-width="1.80" opacity="0.7500" stroke-linecap="round"/>
<text x="560.00" y="697.90" font-size="14.00" fill="#475569" opacity="1.0000" font-weight="600" text-anchor="middle" font-family="sans-serif" letter-spacing="0.00">
<tspan x="560.00" dy="0.00">01-19</tspan></text>
<circle cx="900.00" cy="580.00" r="44.88" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.9500"/>
<circle cx="900.00" cy="580.00" r="37.08" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.5500"/>
<line x1="900.00" y1="624.88" x2="900.00" y2="640.88" stroke="#7dd3fc" stroke-width="1.80" opacity="0.7500" stroke-linecap="round"/>
<text x="900.00" y="658.88" font-size="14.00" fill="#475569" opacity="1.0000" font-weight="600" text-anchor="middle" font-family="sans-serif" letter-spacing="0.00">
<tspan x="900.00" dy="0.00">01-26</tspan></text>
<circle cx="1240.00" cy="580.00" r="47.78" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.9500"/>
<circle cx="1240.00" cy="580.00" r="39.98" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.5500"/>
<line x1="1240.00" y1="627.78" x2="1240.00" y2="643.78" stroke="#7dd3fc" stroke-width="1.80" opacity="0.7500" stroke-linecap="round"/>
<text x="1240.00" y="661.78" font-size="14.00" fill="#475569" opacity="1.0000" font-weight="600" text-anchor="middle" font-family="sans-serif" letter-spacing="0.00">
<tspan x="1240.00" dy="0.00">02-02</tspan></text>
<circle cx="1580.00" cy="580.00" r="44.88" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.9500"/>
<circle cx="1580.00" cy="580.00" r="37.08" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.5500"/>
<line x1="1580.00" y1="624.88" x2="1580.00" y2="640.88" stroke="#7dd3fc" stroke-width="1.80" opacity="0.7500" stroke-linecap="round"/>
<text x="1580.00" y="658.88" font-size="14.00" fill="#475569" opacity="1.0000" font-weight="600" text-anchor="middle" font-family="sans-serif" letter-spacing="0.00">
<tspan x="1580.00" dy="0.00">02-09</tspan></text>
<circle cx="1920.00" cy="580.00" r="44.88" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.9500"/>
<circle cx="1920.00" cy="580.00" r="37.08" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.5500"/>
<line x1="1920.00" y1="624.88" x2="1920.00" y2="640.88" stroke="#7dd3fc" stroke-width="1.80" opacity="0.7500" stroke-linecap="round"/>
<text x="1920.00" y="658.88" font-size="14.00" fill="#475569" opacity="1.0000" font-weight="600" text-anchor="middle" font-family="sans-serif" letter-spacing="0.00">
<tspan x="1920.00" dy="0.00">02-16</tspan></text>
<circle cx="2260.00" cy="580.00" r="49.59" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.9500"/>
<circle cx="2260.00" cy="580.00" r="41.79" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.5500"/>
<line x1="2260.00" y1="629.59" x2="2260.00" y2="645.59" stroke="#7dd3fc" stroke-width="1.80" opacity="0.7500" stroke-linecap="round"/>
<text x="2260.00" y="663.59" font-size="14.00" fill="#475569" opacity="1.0000" font-weight="600" text-anchor="middle" font-family="sans-serif" letter-spacing="0.00">
<tspan x="2260.00" dy="0.00">02-23</tspan></text>
<circle cx="2600.00" cy="580.00" r="44.88" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.9500"/>
<circle cx="2600.00" cy="580.00" r="37.08" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.5500"/>
<line x1="2600.00" y1="624.88" x2="2600.00" y2="640.88" stroke="#7dd3fc" stroke-width="1.80" opacity="0.7500" stroke-linecap="round"/>
<text x="2600.00" y="658.88" font-size="14.00" fill="#475569" opacity="1.0000" font-weight="600" text-anchor="middle" font-family="sans-serif" letter-spacing="0.00">
<tspan x="2600.00" dy="0.00">03-02</tspan></text>
<circle cx="2940.00" cy="580.00" r="44.88" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.9500"/>
<circle cx="2940.00" cy="580.00" r="37.08" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.5500"/>
<line x1="2940.00" y1="624.88" x2="2940.00" y2="640.88" stroke="#7dd3fc" stroke-width="1.80" opacity="0.7500" stroke-linecap="round"/>
<text x="2940.00" y="658.88" font-size="14.00" fill="#475569" opacity="1.0000" font-weight="600" text-anchor="middle" font-family="sans-serif" letter-spacing="0.00">
<tspan x="2940.00" dy="0.00">03-09</tspan></text>
<circle cx="2940.00" cy="920.00" r="49.59" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.9500"/>
<circle cx="2940.00" cy="920.00" r="41.79" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.5500"/>
<line x1="2940.00" y1="969.59" x2="2940.00" y2="985.59" stroke="#7dd3fc" stroke-width="1.80" opacity="0.7500" stroke-linecap="round"/>
<text x="2940.00" y="1003.59" font-size="14.00" fill="#475569" opacity="1.0000" font-weight="600" text-anchor="middle" font-family="sans-serif" letter-spacing="0.00">
<tspan x="2940.00" dy="0.00">03-16</tspan></text>
<circle cx="2600.00" cy="920.00" r="44.88" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.9500"/>
<circle cx="2600.00" cy="920.00" r="37.08" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.5500"/>
<line x1="2600.00" y1="964.88" x2="2600.00" y2="980.88" stroke="#7dd3fc" stroke-width="1.80" opacity="0.7500" stroke-linecap="round"/>
<text x="2600.00" y="998.88" font-size="14.00" fill="#475569" opacity="1.0000" font-weight="600" text-anchor="middle" font-family="sans-serif" letter-spacing="0.00">
<tspan x="2600.00" dy="0.00">03-23</tspan></text>
<circle cx="2260.00" cy="920.00" r="44.88" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.9500"/>
<circle cx="2260.00" cy="920.00" r="37.08" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.5500"/>
<line x1="2260.00" y1="964.88" x2="2260.00" y2="980.88" stroke="#7dd3fc" stroke-width="1.80" opacity="0.7500" stroke-linecap="round"/>
<text x="2260.00" y="998.88" font-size="14.00" fill="#475569" opacity="1.0000" font-weight="600" text-anchor="middle" font-family="sans-serif" letter-spacing="0.00">
<tspan x="2260.00" dy="0.00">03-30</tspan></text>
<circle cx="1920.00" cy="920.00" r="79.11" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.9500"/>
<circle cx="1920.00" cy="920.00" r="71.31" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.5500"/>
<line x1="1920.00" y1="999.11" x2="1920.00" y2="1015.11" stroke="#7dd3fc" stroke-width="1.80" opacity="0.7500" stroke-linecap="round"/>
<text x="1920.00" y="1033.11" font-size="14.00" fill="#475569" opacity="1.0000" font-weight="600" text-anchor="middle" font-family="sans-serif" letter-spacing="0.00">
<tspan x="1920.00" dy="0.00">04-06</tspan></text>
<circle cx="1580.00" cy="920.00" r="102.19" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.9500"/>
<circle cx="1580.00" cy="920.00" r="94.39" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.5500"/>
<line x1="1580.00" y1="1022.19" x2="1580.00" y2="1038.19" stroke="#7dd3fc" stroke-width="1.80" opacity="0.7500" stroke-linecap="round"/>
<text x="1580.00" y="1056.19" font-size="14.00" fill="#475569" opacity="1.0000" font-weight="600" text-anchor="middle" font-family="sans-serif" letter-spacing="0.00">
<tspan x="1580.00" dy="0.00">04-13</tspan></text>
<circle cx="1240.00" cy="920.00" r="91.58" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.9500"/>
<circle cx="1240.00" cy="920.00" r="83.78" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.5500"/>
<line x1="1240.00" y1="1011.58" x2="1240.00" y2="1027.58" stroke="#7dd3fc" stroke-width="1.80" opacity="0.7500" stroke-linecap="round"/>
<text x="1240.00" y="1045.58" font-size="14.00" fill="#475569" opacity="1.0000" font-weight="600" text-anchor="middle" font-family="sans-serif" letter-spacing="0.00">
<tspan x="1240.00" dy="0.00">04-20</tspan></text>
<circle cx="900.00" cy="920.00" r="114.62" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.9500"/>
<circle cx="900.00" cy="920.00" r="106.82" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.5500"/>
<line x1="900.00" y1="1034.62" x2="900.00" y2="1050.62" stroke="#7dd3fc" stroke-width="1.80" opacity="0.7500" stroke-linecap="round"/>
<text x="900.00" y="1068.62" font-size="14.00" fill="#475569" opacity="1.0000" font-weight="600" text-anchor="middle" font-family="sans-serif" letter-spacing="0.00">
<tspan x="900.00" dy="0.00">04-27</tspan></text>
<circle cx="560.00" cy="920.00" r="81.19" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.9500"/>
<circle cx="560.00" cy="920.00" r="73.39" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.5500"/>
<line x1="560.00" y1="1001.19" x2="560.00" y2="1017.19" stroke="#7dd3fc" stroke-width="1.80" opacity="0.7500" stroke-linecap="round"/>
<text x="560.00" y="1035.19" font-size="14.00" fill="#475569" opacity="1.0000" font-weight="600" text-anchor="middle" font-family="sans-serif" letter-spacing="0.00">
<tspan x="560.00" dy="0.00">05-04</tspan></text>
<circle cx="220.00" cy="920.00" r="85.87" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.9500"/>
<circle cx="220.00" cy="920.00" r="78.07" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.5500"/>
<line x1="220.00" y1="1005.87" x2="220.00" y2="1021.87" stroke="#7dd3fc" stroke-width="1.80" opacity="0.7500" stroke-linecap="round"/>
<text x="220.00" y="1039.87" font-size="14.00" fill="#475569" opacity="1.0000" font-weight="600" text-anchor="middle" font-family="sans-serif" letter-spacing="0.00">
<tspan x="220.00" dy="0.00">05-11</tspan></text>
<circle cx="220.00" cy="1260.00" r="53.83" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.9500"/>
<circle cx="220.00" cy="1260.00" r="46.03" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.5500"/>
<line x1="220.00" y1="1313.83" x2="220.00" y2="1329.83" stroke="#7dd3fc" stroke-width="1.80" opacity="0.7500" stroke-linecap="round"/>
<text x="220.00" y="1347.83" font-size="14.00" fill="#475569" opacity="1.0000" font-weight="600" text-anchor="middle" font-family="sans-serif" letter-spacing="0.00">
<tspan x="220.00" dy="0.00">05-18</tspan></text>
<circle cx="560.00" cy="1260.00" r="77.68" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.9500"/>
<circle cx="560.00" cy="1260.00" r="69.88" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.5500"/>
<line x1="560.00" y1="1337.68" x2="560.00" y2="1353.68" stroke="#7dd3fc" stroke-width="1.80" opacity="0.7500" stroke-linecap="round"/>
<text x="560.00" y="1371.68" font-size="14.00" fill="#475569" opacity="1.0000" font-weight="600" text-anchor="middle" font-family="sans-serif" letter-spacing="0.00">
<tspan x="560.00" dy="0.00">05-25</tspan></text>
<circle cx="900.00" cy="1260.00" r="63.27" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.9500"/>
<circle cx="900.00" cy="1260.00" r="55.47" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.5500"/>
<line x1="900.00" y1="1323.27" x2="900.00" y2="1339.27" stroke="#7dd3fc" stroke-width="1.80" opacity="0.7500" stroke-linecap="round"/>
<text x="900.00" y="1357.27" font-size="14.00" fill="#475569" opacity="1.0000" font-weight="600" text-anchor="middle" font-family="sans-serif" letter-spacing="0.00">
<tspan x="900.00" dy="0.00">06-01</tspan></text>
<circle cx="1240.00" cy="1260.00" r="44.88" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.9500"/>
<circle cx="1240.00" cy="1260.00" r="37.08" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.5500"/>
<line x1="1240.00" y1="1304.88" x2="1240.00" y2="1320.88" stroke="#7dd3fc" stroke-width="1.80" opacity="0.7500" stroke-linecap="round"/>
<text x="1240.00" y="1338.88" font-size="14.00" fill="#475569" opacity="1.0000" font-weight="600" text-anchor="middle" font-family="sans-serif" letter-spacing="0.00">
<tspan x="1240.00" dy="0.00">06-08</tspan></text>
<circle cx="1580.00" cy="1260.00" r="44.88" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.9500"/>
<circle cx="1580.00" cy="1260.00" r="37.08" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.5500"/>
<line x1="1580.00" y1="1304.88" x2="1580.00" y2="1320.88" stroke="#7dd3fc" stroke-width="1.80" opacity="0.7500" stroke-linecap="round"/>
<text x="1580.00" y="1338.88" font-size="14.00" fill="#475569" opacity="1.0000" font-weight="600" text-anchor="middle" font-family="sans-serif" letter-spacing="0.00">
<tspan x="1580.00" dy="0.00">06-15</tspan></text>
<circle cx="1920.00" cy="1260.00" r="51.14" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.9500"/>
<circle cx="1920.00" cy="1260.00" r="43.34" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.5500"/>
<line x1="1920.00" y1="1311.14" x2="1920.00" y2="1327.14" stroke="#7dd3fc" stroke-width="1.80" opacity="0.7500" stroke-linecap="round"/>
<text x="1920.00" y="1345.14" font-size="14.00" fill="#475569" opacity="1.0000" font-weight="600" text-anchor="middle" font-family="sans-serif" letter-spacing="0.00">
<tspan x="1920.00" dy="0.00">06-22</tspan></text>
<circle cx="2260.00" cy="1260.00" r="47.78" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.9500"/>
<circle cx="2260.00" cy="1260.00" r="39.98" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.5500"/>
<line x1="2260.00" y1="1307.78" x2="2260.00" y2="1323.78" stroke="#7dd3fc" stroke-width="1.80" opacity="0.7500" stroke-linecap="round"/>
<text x="2260.00" y="1341.78" font-size="14.00" fill="#475569" opacity="1.0000" font-weight="600" text-anchor="middle" font-family="sans-serif" letter-spacing="0.00">
<tspan x="2260.00" dy="0.00">06-29</tspan></text>
<circle cx="2600.00" cy="1260.00" r="44.88" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.9500"/>
<circle cx="2600.00" cy="1260.00" r="37.08" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.5500"/>
<line x1="2600.00" y1="1304.88" x2="2600.00" y2="1320.88" stroke="#7dd3fc" stroke-width="1.80" opacity="0.7500" stroke-linecap="round"/>
<text x="2600.00" y="1338.88" font-size="14.00" fill="#475569" opacity="1.0000" font-weight="600" text-anchor="middle" font-family="sans-serif" letter-spacing="0.00">
<tspan x="2600.00" dy="0.00">07-06</tspan></text>
<circle cx="2940.00" cy="1260.00" r="149.60" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.9500"/>
<circle cx="2940.00" cy="1260.00" r="141.80" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.5500"/>
<line x1="2940.00" y1="1409.60" x2="2940.00" y2="1425.60" stroke="#7dd3fc" stroke-width="1.80" opacity="0.7500" stroke-linecap="round"/>
<text x="2940.00" y="1443.60" font-size="14.00" fill="#475569" opacity="1.0000" font-weight="600" text-anchor="middle" font-family="sans-serif" letter-spacing="0.00">
<tspan x="2940.00" dy="0.00">07-13</tspan></text>
<circle cx="2940.00" cy="1600.00" r="131.92" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.9500"/>
<circle cx="2940.00" cy="1600.00" r="124.12" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.5500"/>
<line x1="2940.00" y1="1731.92" x2="2940.00" y2="1747.92" stroke="#7dd3fc" stroke-width="1.80" opacity="0.7500" stroke-linecap="round"/>
<text x="2940.00" y="1765.92" font-size="14.00" fill="#475569" opacity="1.0000" font-weight="600" text-anchor="middle" font-family="sans-serif" letter-spacing="0.00">
<tspan x="2940.00" dy="0.00">07-20</tspan></text>
<circle cx="2600.00" cy="1600.00" r="94.02" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.9500"/>
<circle cx="2600.00" cy="1600.00" r="86.22" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.5500"/>
<line x1="2600.00" y1="1694.02" x2="2600.00" y2="1710.02" stroke="#7dd3fc" stroke-width="1.80" opacity="0.7500" stroke-linecap="round"/>
<text x="2600.00" y="1728.02" font-size="14.00" fill="#475569" opacity="1.0000" font-weight="600" text-anchor="middle" font-family="sans-serif" letter-spacing="0.00">
<tspan x="2600.00" dy="0.00">07-27</tspan></text>
<circle cx="2260.00" cy="1600.00" r="44.88" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.9500"/>
<circle cx="2260.00" cy="1600.00" r="37.08" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.5500"/>
<line x1="2260.00" y1="1644.88" x2="2260.00" y2="1660.88" stroke="#7dd3fc" stroke-width="1.80" opacity="0.7500" stroke-linecap="round"/>
<text x="2260.00" y="1678.88" font-size="14.00" fill="#475569" opacity="1.0000" font-weight="600" text-anchor="middle" font-family="sans-serif" letter-spacing="0.00">
<tspan x="2260.00" dy="0.00">08-03</tspan></text>
<circle cx="1920.00" cy="1600.00" r="118.73" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.9500"/>
<circle cx="1920.00" cy="1600.00" r="110.93" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.5500"/>
<line x1="1920.00" y1="1718.73" x2="1920.00" y2="1734.73" stroke="#7dd3fc" stroke-width="1.80" opacity="0.7500" stroke-linecap="round"/>
<text x="1920.00" y="1752.73" font-size="14.00" fill="#475569" opacity="1.0000" font-weight="600" text-anchor="middle" font-family="sans-serif" letter-spacing="0.00">
<tspan x="1920.00" dy="0.00">08-10</tspan></text>
<circle cx="1580.00" cy="1600.00" r="83.90" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.9500"/>
<circle cx="1580.00" cy="1600.00" r="76.10" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.5500"/>
<line x1="1580.00" y1="1683.90" x2="1580.00" y2="1699.90" stroke="#7dd3fc" stroke-width="1.80" opacity="0.7500" stroke-linecap="round"/>
<text x="1580.00" y="1717.90" font-size="14.00" fill="#475569" opacity="1.0000" font-weight="600" text-anchor="middle" font-family="sans-serif" letter-spacing="0.00">
<tspan x="1580.00" dy="0.00">08-17</tspan></text>
<circle cx="1240.00" cy="1600.00" r="62.34" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.9500"/>
<circle cx="1240.00" cy="1600.00" r="54.54" fill="none" stroke="#7dd3fc" stroke-width="3.00" opacity="0.5500"/>
<line x1="1240.00" y1="1662.34" x2="1240.00" y2="1678.34" stroke="#7dd3fc" stroke-width="1.80" opacity="0.7500" stroke-linecap="round"/>
<text x="1240.00" y="1696.34" font-size="14.00" fill="#475569" opacity="1.0000" font-weight="600" text-anchor="middle" font-family="sans-serif" letter-spacing="0.00">
<tspan x="1240.00" dy="0.00">08-24</tspan></text>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="0" cx="219.28" cy="582.53" r="10.05" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.22" opacity="0.9500" data-sp-name="m0" pointer-events="all"><title>FeurKing (feur25)
init
January 17, 2026 · +5060/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="1" cx="240.73" cy="582.53" r="8.52" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.73" opacity="0.9500" data-sp-name="m1" pointer-events="all"><title>FeurKing (feur25)
feat(plot): split different plots
January 18, 2026 · +1476/-615</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="2" cx="231.46" cy="599.80" r="8.20" fill="#ec4899" stroke="#ffffff" stroke-width="2.62" opacity="0.9500" data-sp-name="m2" pointer-events="all"><title>FeurKing (feur25)
feat: 3d features interface
January 18, 2026 · +730/-910</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="3" cx="231.44" cy="565.58" r="7.93" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.54" opacity="0.9500" data-sp-name="m3" pointer-events="all"><title>FeurKing (feur25)
feat: create generic method using in chart script
January 18, 2026 · +1172/-119</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="4" cx="213.05" cy="562.76" r="7.79" fill="#ec4899" stroke="#ffffff" stroke-width="2.49" opacity="0.9500" data-sp-name="m4" pointer-events="all"><title>FeurKing (feur25)
refractor: chart &amp; plot scripts
January 18, 2026 · +228/-909</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="5" cx="212.92" cy="602.04" r="7.59" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.43" opacity="0.9500" data-sp-name="m5" pointer-events="all"><title>FeurKing (feur25)
feat: data processoring features
January 18, 2026 · +918/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="6" cx="200.03" cy="575.52" r="7.55" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.42" opacity="0.9500" data-sp-name="m6" pointer-events="all"><title>FeurKing (feur25)
feat: wiki command Framework
January 18, 2026 · +882/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="7" cx="197.64" cy="593.05" r="7.26" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.32" opacity="0.9500" data-sp-name="m7" pointer-events="all"><title>FeurKing (feur25)
feat: removed isometric plan to real 3d plan
January 18, 2026 · +607/-14</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="8" cx="195.74" cy="558.44" r="7.17" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.30" opacity="0.9500" data-sp-name="m8" pointer-events="all"><title>FeurKing (feur25)
feat: plot orientaion (vertical or horizontal siwtch button &amp; command)
January 18, 2026 · +351/-198</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="9" cx="224.43" cy="549.08" r="7.12" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.28" opacity="0.9500" data-sp-name="m9" pointer-events="all"><title>FeurKing (feur25)
fix: scatter plot point restrored
January 18, 2026 · +301/-207</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="10" cx="223.43" cy="616.13" r="7.12" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.28" opacity="0.9500" data-sp-name="m10" pointer-events="all"><title>FeurKing (feur25)
feat: 3d model - optimized less boilerplate
January 18, 2026 · +311/-194</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="11" cx="249.32" cy="566.16" r="7.09" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.27" opacity="0.9500" data-sp-name="m11" pointer-events="all"><title>FeurKing (feur25)
fix!: 3d plot display
January 18, 2026 · +315/-168</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="12" cx="249.53" cy="598.71" r="7.02" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.25" opacity="0.9500" data-sp-name="m12" pointer-events="all"><title>FeurKing (feur25)
style: scatter plot updating (remove background)
January 18, 2026 · +232/-205</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="13" cx="184.18" cy="582.56" r="6.92" fill="#ec4899" stroke="#ffffff" stroke-width="2.22" opacity="0.9500" data-sp-name="m13" pointer-events="all"><title>FeurKing (feur25)
fix: pattern plot class
January 18, 2026 · +24/-347</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="14" cx="197.52" cy="610.11" r="6.92" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.21" opacity="0.9500" data-sp-name="m14" pointer-events="all"><title>FeurKing (feur25)
feat: 3d plots
January 18, 2026 · +364/-5</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="15" cx="207.39" cy="546.12" r="6.90" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.21" opacity="0.9500" data-sp-name="m15" pointer-events="all"><title>FeurKing (feur25)
feat: tranform plot selection
January 18, 2026 · +355/-5</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="16" cx="241.24" cy="550.83" r="6.90" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.21" opacity="0.9500" data-sp-name="m16" pointer-events="all"><title>FeurKing (feur25)
feat: all plot in my app heritage of native functions
January 18, 2026 · +295/-64</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="17" cx="240.21" cy="615.39" r="6.79" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.17" opacity="0.9500" data-sp-name="m17" pointer-events="all"><title>FeurKing (feur25)
fix: hover lore/context out of frame
January 18, 2026 · +162/-131</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="18" cx="258.67" cy="579.99" r="6.73" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.15" opacity="0.9500" data-sp-name="m18" pointer-events="all"><title>FeurKing (feur25)
fix: bar plot
January 18, 2026 · +193/-63</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="19" cx="181.85" cy="598.90" r="6.70" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.14" opacity="0.9500" data-sp-name="m19" pointer-events="all"><title>FeurKing (feur25)
feat(chart): image loader in hover object
January 17, 2026 · +194/-49</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="20" cx="181.00" cy="566.38" r="6.69" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.14" opacity="0.9500" data-sp-name="m20" pointer-events="all"><title>FeurKing (feur25)
feat: plot cache system (color - projection)
January 18, 2026 · +224/-12</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="21" cx="208.12" cy="622.73" r="6.68" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.14" opacity="0.9500" data-sp-name="m21" pointer-events="all"><title>FeurKing (feur25)
feat!: chart plot updated using generic method
January 18, 2026 · +120/-114</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="22" cx="265.58" cy="594.70" r="6.64" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.12" opacity="0.9500" data-sp-name="m22" pointer-events="all"><title>FeurKing (feur25)
feat: 3d hover plot selection
January 18, 2026 · +199/-14</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="23" cx="256.39" cy="613.72" r="6.60" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.11" opacity="0.9500" data-sp-name="m23" pointer-events="all"><title>FeurKing (feur25)
fix: transform switch plot
January 18, 2026 · +170/-24</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="24" cx="218.11" cy="533.75" r="6.58" fill="#ec4899" stroke="#ffffff" stroke-width="2.11" opacity="0.9500" data-sp-name="m24" pointer-events="all"><title>FeurKing (feur25)
fix: hover object content in 3d plan
January 18, 2026 · +82/-105</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="25" cx="191.50" cy="542.42" r="6.52" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.09" opacity="0.9500" data-sp-name="m25" pointer-events="all"><title>FeurKing (feur25)
feat: render toollip lore updated
January 18, 2026 · +100/-60</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="26" cx="234.50" cy="535.99" r="6.52" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.09" opacity="0.9500" data-sp-name="m26" pointer-events="all"><title>FeurKing (feur25)
feat: hashmap - hover graph
January 17, 2026 · +80/-78</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="27" cx="257.51" cy="551.86" r="6.52" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.09" opacity="0.9500" data-sp-name="m27" pointer-events="all"><title>FeurKing (feur25)
feat(chart): processor feature, display with a controller button
January 18, 2026 · +157/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="28" cx="232.76" cy="629.73" r="6.49" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.08" opacity="0.9500" data-sp-name="m28" pointer-events="all"><title>FeurKing (feur25)
move: plot scripts
January 18, 2026 · +97/-49</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="29" cx="181.99" cy="614.95" r="6.47" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.07" opacity="0.9500" data-sp-name="m29" pointer-events="all"><title>FeurKing (feur25)
feat(chart): hover content - frame scaling
January 17, 2026 · +92/-47</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="30" cx="265.72" cy="565.57" r="6.44" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.06" opacity="0.9500" data-sp-name="m30" pointer-events="all"><title>FeurKing (feur25)
feat: mouse drag rotation control
January 18, 2026 · +77/-51</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="31" cx="169.33" cy="589.00" r="6.38" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.04" opacity="0.9500" data-sp-name="m31" pointer-events="all"><title>FeurKing (feur25)
feat(camera): 3d dimension perspective
January 18, 2026 · +99/-6</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="32" cx="192.68" cy="626.39" r="6.30" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.02" opacity="0.9500" data-sp-name="m32" pointer-events="all"><title>FeurKing (feur25)
refactor(sphere_renderer): removed &amp; increase by 3 circle in scatter plot
January 18, 2026 · +55/-26</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="33" cx="178.21" cy="550.77" r="6.30" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.01" opacity="0.9500" data-sp-name="m33" pointer-events="all"><title>FeurKing (feur25)
fix: 3d add some range
January 18, 2026 · +57/-22</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="34" cx="218.06" cy="635.02" r="6.25" fill="#ec4899" stroke="#ffffff" stroke-width="2.00" opacity="0.9500" data-sp-name="m34" pointer-events="all"><title>FeurKing (feur25)
style: remove useless border in scatter plot
January 18, 2026 · +32/-33</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="35" cx="167.03" cy="573.70" r="6.21" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.99" opacity="0.9500" data-sp-name="m35" pointer-events="all"><title>FeurKing (feur25)
style(chart): hover removed background frame
January 18, 2026 · +30/-25</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="36" cx="202.72" cy="530.83" r="6.20" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.98" opacity="0.9500" data-sp-name="m36" pointer-events="all"><title>FeurKing (feur25)
feat: asc / desc method for data
January 18, 2026 · +52/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="37" cx="249.99" cy="537.50" r="6.16" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.97" opacity="0.9500" data-sp-name="m37" pointer-events="all"><title>FeurKing (feur25)
fix: index mapping - reorganizer when use asc/desc method
January 18, 2026 · +35/-10</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="38" cx="249.86" cy="627.86" r="6.10" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.95" opacity="0.9500" data-sp-name="m38" pointer-events="all"><title>FeurKing (feur25)
style: plots image loading
January 18, 2026 · +32/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="39" cx="274.27" cy="581.73" r="6.08" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.95" opacity="0.9500" data-sp-name="m39" pointer-events="all"><title>FeurKing (feur25)
style: scatter plot text orientation
January 18, 2026 · +19/-10</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="40" cx="168.63" cy="607.27" r="6.06" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.94" opacity="0.9500" data-sp-name="m40" pointer-events="all"><title>FeurKing (feur25)
style(chart): fix bar spacing
January 18, 2026 · +15/-10</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="41" cx="203.08" cy="637.48" r="6.02" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.93" opacity="0.9500" data-sp-name="m41" pointer-events="all"><title>FeurKing (feur25)
feat: grid scaling 3d plot
January 18, 2026 · +17/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="42" cx="271.04" cy="609.09" r="5.88" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.88" opacity="0.9500" data-sp-name="m42" pointer-events="all"><title>FeurKing (feur25)
feat: add scrollbar for too long plot
January 18, 2026 · +2/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="43" cx="165.51" cy="558.83" r="5.86" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.88" opacity="0.9500" data-sp-name="m43" pointer-events="all"><title>FeurKing (feur25)
feat(bar): remove useless import in bar plot
January 18, 2026 · +2/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="44" cx="228.09" cy="522.25" r="5.76" fill="#f4b400" stroke="#ffffff" stroke-width="1.84" opacity="0.9500" data-sp-name="m44" pointer-events="all"><title>FeurKing (feur25)
first commit
January 17, 2026 · +0/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="45" cx="560.74" cy="580.18" r="10.90" fill="#ec4899" stroke="#ffffff" stroke-width="3.49" opacity="0.9500" data-sp-name="m45" pointer-events="all"><title>FeurKing (feur25)
fix!: clearing all olds scripts
January 25, 2026 · +3217/-4042</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="46" cx="583.49" cy="580.18" r="8.97" fill="#ec4899" stroke="#ffffff" stroke-width="2.87" opacity="0.9500" data-sp-name="m46" pointer-events="all"><title>FeurKing (feur25)
removed: render folder
January 21, 2026 · +0/-2829</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="47" cx="573.90" cy="597.73" r="8.15" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.61" opacity="0.9500" data-sp-name="m47" pointer-events="all"><title>FeurKing (feur25)
feat(html): generated html interractive
January 20, 2026 · +1203/-365</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="48" cx="573.86" cy="563.14" r="7.72" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.47" opacity="0.9500" data-sp-name="m48" pointer-events="all"><title>FeurKing (feur25)
feat: fast seraplot - svg create
January 19, 2026 · +1061/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="49" cx="555.59" cy="600.87" r="7.54" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.41" opacity="0.9500" data-sp-name="m49" pointer-events="all"><title>FeurKing (feur25)
feat: batch / cache pipeline
January 19, 2026 · +829/-44</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="50" cx="556.17" cy="559.43" r="7.48" fill="#ec4899" stroke="#ffffff" stroke-width="2.39" opacity="0.9500" data-sp-name="m50" pointer-events="all"><title>FeurKing (feur25)
feat(wiki): select programation langage
January 19, 2026 · +389/-420</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="51" cx="541.75" cy="589.61" r="7.42" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.38" opacity="0.9500" data-sp-name="m51" pointer-events="all"><title>FeurKing (feur25)
feat: wiki interface
January 19, 2026 · +519/-241</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="52" cx="542.31" cy="570.19" r="7.19" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.30" opacity="0.9500" data-sp-name="m52" pointer-events="all"><title>FeurKing (feur25)
feat: simplifier hover content &amp; more manageable
January 21, 2026 · +449/-112</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="53" cx="527.73" cy="579.28" r="7.11" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.28" opacity="0.9500" data-sp-name="m53" pointer-events="all"><title>FeurKing (feur25)
feat(plot): 3d plot controller
January 21, 2026 · +405/-99</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="54" cx="539.88" cy="553.22" r="7.07" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.26" opacity="0.9500" data-sp-name="m54" pointer-events="all"><title>FeurKing (feur25)
style: code better
January 19, 2026 · +255/-218</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="55" cx="539.16" cy="606.75" r="7.03" fill="#ec4899" stroke="#ffffff" stroke-width="2.25" opacity="0.9500" data-sp-name="m55" pointer-events="all"><title>FeurKing (feur25)
fix: elements selected
January 21, 2026 · +200/-244</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="56" cx="567.85" cy="546.59" r="7.01" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.24" opacity="0.9500" data-sp-name="m56" pointer-events="all"><title>FeurKing (feur25)
feat(plot): generic template for chart group
January 21, 2026 · +377/-49</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="57" cx="566.73" cy="614.25" r="6.98" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.23" opacity="0.9500" data-sp-name="m57" pointer-events="all"><title>FeurKing (feur25)
fix: svg renderer, struct make more generic
January 20, 2026 · +219/-192</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="58" cx="591.23" cy="563.26" r="6.76" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.16" opacity="0.9500" data-sp-name="m58" pointer-events="all"><title>FeurKing (feur25)
feat: button builder
January 19, 2026 · +228/-49</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="59" cx="591.66" cy="596.90" r="6.75" fill="#ec4899" stroke="#ffffff" stroke-width="2.16" opacity="0.9500" data-sp-name="m59" pointer-events="all"><title>FeurKing (feur25)
fix(chart): duplicate sorted elements
January 19, 2026 · +49/-222</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="60" cx="525.93" cy="595.90" r="6.72" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.15" opacity="0.9500" data-sp-name="m60" pointer-events="all"><title>FeurKing (feur25)
feat(html): added some button to interact with graph
January 21, 2026 · +255/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="61" cx="526.12" cy="562.64" r="6.72" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.15" opacity="0.9500" data-sp-name="m61" pointer-events="all"><title>FeurKing (feur25)
move: some &#x27;_3d&#x27; scripts to general folder
January 21, 2026 · +128/-127</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="62" cx="551.98" cy="541.76" r="6.71" fill="#ec4899" stroke="#ffffff" stroke-width="2.15" opacity="0.9500" data-sp-name="m62" pointer-events="all"><title>FeurKing (feur25)
fix(bindings): removed c_render script
January 21, 2026 · +1/-248</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="63" cx="584.28" cy="548.52" r="6.65" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.13" opacity="0.9500" data-sp-name="m63" pointer-events="all"><title>FeurKing (feur25)
fix!: items selection
January 21, 2026 · +176/-42</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="64" cx="583.16" cy="612.77" r="6.63" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.12" opacity="0.9500" data-sp-name="m64" pointer-events="all"><title>FeurKing (feur25)
feat(chart): selection click
January 21, 2026 · +207/-3</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="65" cx="550.81" cy="618.44" r="6.59" fill="#ec4899" stroke="#ffffff" stroke-width="2.11" opacity="0.9500" data-sp-name="m65" pointer-events="all"><title>FeurKing (feur25)
style(chart): use builder
January 19, 2026 · +68/-123</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="66" cx="601.38" cy="575.88" r="6.55" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.10" opacity="0.9500" data-sp-name="m66" pointer-events="all"><title>FeurKing (feur25)
feat: batch queued - pre-allocated vectors
January 19, 2026 · +118/-55</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="67" cx="606.40" cy="590.81" r="6.32" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.02" opacity="0.9500" data-sp-name="m67" pointer-events="all"><title>FeurKing (feur25)
fix(fast_render): plot wrong plot exported
January 20, 2026 · +77/-9</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="68" cx="513.15" cy="586.49" r="6.27" fill="#ec4899" stroke="#ffffff" stroke-width="2.01" opacity="0.9500" data-sp-name="m68" pointer-events="all"><title>FeurKing (feur25)
feat(_3d): generic get_3d_positions method
January 20, 2026 · +35/-36</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="69" cx="523.73" cy="611.62" r="6.27" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.01" opacity="0.9500" data-sp-name="m69" pointer-events="all"><title>FeurKing (feur25)
feat: set completed system for registering type plot
January 21, 2026 · +41/-30</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="70" cx="512.81" cy="571.15" r="6.20" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.98" opacity="0.9500" data-sp-name="m70" pointer-events="all"><title>FeurKing (feur25)
feat(chart): stats updated each operation set
January 20, 2026 · +30/-22</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="71" cx="525.04" cy="546.89" r="6.19" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.98" opacity="0.9500" data-sp-name="m71" pointer-events="all"><title>FeurKing (feur25)
fix: bar plot horizontal display
January 19, 2026 · +44/-6</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="72" cx="598.74" cy="611.02" r="6.16" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.97" opacity="0.9500" data-sp-name="m72" pointer-events="all"><title>FeurKing (feur25)
feat(wiki): add rust docs
January 20, 2026 · +43/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="73" cx="536.88" cy="537.34" r="6.14" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.97" opacity="0.9500" data-sp-name="m73" pointer-events="all"><title>FeurKing (feur25)
fix: vertical (scatter &amp; line plot) html
January 20, 2026 · +28/-12</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="74" cx="535.72" cy="622.43" r="6.14" fill="#ec4899" stroke="#ffffff" stroke-width="1.96" opacity="0.9500" data-sp-name="m74" pointer-events="all"><title>FeurKing (feur25)
fix(bar_3d): method useless renderer removed
January 19, 2026 · +3/-36</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="75" cx="563.58" cy="531.15" r="6.13" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.96" opacity="0.9500" data-sp-name="m75" pointer-events="all"><title>FeurKing (feur25)
rename: folder &#x27;types&#x27; to &#x27;default&#x27;
January 21, 2026 · +19/-19</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="76" cx="561.84" cy="629.48" r="6.13" fill="#ec4899" stroke="#ffffff" stroke-width="1.96" opacity="0.9500" data-sp-name="m76" pointer-events="all"><title>FeurKing (feur25)
feat(fats_render): simple chart type config (size)
January 20, 2026 · +8/-29</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="77" cx="599.81" cy="550.08" r="6.08" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.95" opacity="0.9500" data-sp-name="m77" pointer-events="all"><title>FeurKing (feur25)
feat(wiki): documentation search query
January 19, 2026 · +25/-3</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="78" cx="578.28" cy="534.20" r="5.99" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.92" opacity="0.9500" data-sp-name="m78" pointer-events="all"><title>FeurKing (feur25)
fix(chart): limit to current points
January 20, 2026 · +10/-5</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="79" cx="576.59" cy="626.81" r="5.99" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.92" opacity="0.9500" data-sp-name="m79" pointer-events="all"><title>FeurKing (feur25)
style(chart): map_point method simplified
January 20, 2026 · +8/-6</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="80" cx="608.47" cy="562.22" r="5.95" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.90" opacity="0.9500" data-sp-name="m80" pointer-events="all"><title>FeurKing (feur25)
move: scale_renderer script to global folder (plot)
January 21, 2026 · +5/-5</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="81" cx="511.46" cy="601.42" r="5.88" fill="#ec4899" stroke="#ffffff" stroke-width="1.88" opacity="0.9500" data-sp-name="m81" pointer-events="all"><title>FeurKing (feur25)
fix(chart): set_current_chart_group in default directory, replace to controller
January 21, 2026 · +1/-3</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="82" cx="512.05" cy="556.23" r="5.86" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.88" opacity="0.9500" data-sp-name="m82" pointer-events="all"><title>FeurKing (feur25)
style: wiki position set to right
January 19, 2026 · +2/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="83" cx="592.91" cy="535.79" r="5.85" fill="#ec4899" stroke="#ffffff" stroke-width="1.87" opacity="0.9500" data-sp-name="m83" pointer-events="all"><title>FeurKing (feur25)
fix: removed point in bar edge
January 19, 2026 · +0/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="84" cx="546.14" cy="633.03" r="5.85" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.87" opacity="0.9500" data-sp-name="m84" pointer-events="all"><title>FeurKing (feur25)
fix: hover black color
January 21, 2026 · +1/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="85" cx="547.53" cy="526.97" r="5.85" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.87" opacity="0.9500" data-sp-name="m85" pointer-events="all"><title>FeurKing (feur25)
fix(chart): comment unusing variable
January 21, 2026 · +1/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="86" cx="1240.00" cy="580.00" r="6.13" fill="#ec4899" stroke="#ffffff" stroke-width="1.96" opacity="0.9500" data-sp-name="m86" pointer-events="all"><title>FeurKing (feur25)
fix: removed plot builder
February 2, 2026 · +0/-38</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="87" cx="2252.59" cy="580.00" r="6.07" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.94" opacity="0.9500" data-sp-name="m87" pointer-events="all"><title>FeurKing (feur25)
feat(asset): set app logo
February 26, 2026 · +24/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="88" cx="2267.51" cy="580.00" r="5.97" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.91" opacity="0.9500" data-sp-name="m88" pointer-events="all"><title>FeurKing (feur25)
fix(_3d): hover display content
February 26, 2026 · +10/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="89" cx="2932.29" cy="920.00" r="10.31" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.30" opacity="0.9500" data-sp-name="m89" pointer-events="all"><title>FeurKing (feur25)
feat: new groups of plot; map plots
March 16, 2026 · +5676/-24</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="90" cx="2951.75" cy="920.00" r="6.27" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.01" opacity="0.9500" data-sp-name="m90" pointer-events="all"><title>FeurKing (feur25)
style(manager): remove french text
March 19, 2026 · +56/-16</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="91" cx="1922.55" cy="920.73" r="9.55" fill="#ec4899" stroke="#ffffff" stroke-width="3.06" opacity="0.9500" data-sp-name="m91" pointer-events="all"><title>FeurKing (feur25)
feat: wire hover to all charts, add legend_position, normalize series_names, add docstrings
April 11, 2026 · +1924/-2029</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="92" cx="1944.15" cy="920.73" r="9.16" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.93" opacity="0.9500" data-sp-name="m92" pointer-events="all"><title>FeurKing (feur25)
feat: increase speed generated html plot
April 8, 2026 · +2547/-637</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="93" cx="1933.73" cy="939.01" r="9.00" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.88" opacity="0.9500" data-sp-name="m93" pointer-events="all"><title>FeurKing (feur25)
feat: world map &amp; statistical graph
April 8, 2026 · +2838/-40</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="94" cx="1913.04" cy="939.75" r="8.83" fill="#ec4899" stroke="#ffffff" stroke-width="2.83" opacity="0.9500" data-sp-name="m94" pointer-events="all"><title>FeurKing (feur25)
feat: python register plot
April 9, 2026 · +1086/-1509</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="95" cx="1933.72" cy="902.95" r="8.57" fill="#ec4899" stroke="#ffffff" stroke-width="2.74" opacity="0.9500" data-sp-name="m95" pointer-events="all"><title>FeurKing (feur25)
feat: pick your own background color &amp; active or desactivate axis scale
April 12, 2026 · +983/-1186</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="96" cx="1902.20" cy="923.20" r="8.06" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.58" opacity="0.9500" data-sp-name="m96" pointer-events="all"><title>FeurKing (feur25)
feat: style plot remake
April 8, 2026 · +1414/-44</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="97" cx="1914.28" cy="902.03" r="8.02" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.57" opacity="0.9500" data-sp-name="m97" pointer-events="all"><title>FeurKing (feur25)
feat: add radar, lollipop, kde, ridgeline charts + 3D modes (modes 3-6)
April 9, 2026 · +1397/-3</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="98" cx="1895.98" cy="905.59" r="7.74" fill="#ec4899" stroke="#ffffff" stroke-width="2.48" opacity="0.9500" data-sp-name="m98" pointer-events="all"><title>FeurKing (feur25)
refactor: Frame struct DRY across 8 chart renderers
April 10, 2026 · +484/-594</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="99" cx="1924.23" cy="886.44" r="7.60" fill="#ec4899" stroke="#ffffff" stroke-width="2.43" opacity="0.9500" data-sp-name="m99" pointer-events="all"><title>FeurKing (feur25)
feat: add bg_color param to 3D charts (scatter3d, bar3d, line3d)
April 8, 2026 · +212/-719</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="100" cx="1893.87" cy="939.60" r="7.45" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.38" opacity="0.9500" data-sp-name="m100" pointer-events="all"><title>FeurKing (feur25)
v2.3.7: 9 new 3D charts - pie3d, violin3d, heatmap3d, candlestick3d, dumbbell3d, funnel3d, sunburst3d, stacked_bar3d, globe3d - all with real 3D relief/depth
April 10, 2026 · +783/-3</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="101" cx="1952.62" cy="903.18" r="7.45" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.38" opacity="0.9500" data-sp-name="m101" pointer-events="all"><title>FeurKing (feur25)
feat: v2.3.9 — refactor 3D wrappers into individual modules, improve ridgeline/pie/violin/candlestick/sunburst 3D depth
April 10, 2026 · +448/-336</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="102" cx="1923.81" cy="955.54" r="7.40" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.37" opacity="0.9500" data-sp-name="m102" pointer-events="all"><title>FeurKing (feur25)
v2.3.1: fix 3D bindings (radar/kde/ridgeline/lollipop), add bubble/gauge/parallel charts, enhance 3D engine (WASD/QE/shadows/grid), generalize 2D rescale (scatter/area/lollipop)
April 10, 2026 · +697/-43</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="103" cx="1952.50" cy="937.77" r="6.93" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.22" opacity="0.9500" data-sp-name="m103" pointer-events="all"><title>FeurKing (feur25)
v2.3.4: all charts 2000x faster than plotly at all sizes
April 10, 2026 · +245/-133</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="104" cx="1902.01" cy="889.12" r="6.91" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.21" opacity="0.9500" data-sp-name="m104" pointer-events="all"><title>FeurKing (feur25)
deep 3D volume relief for kde ridgeline violin sunburst
April 10, 2026 · +197/-167</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="105" cx="1884.86" cy="919.10" r="6.88" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.20" opacity="0.9500" data-sp-name="m105" pointer-events="all"><title>FeurKing (feur25)
feat: add wordcloud, candlestick, dumbbell chart types with Python bindings
April 9, 2026 · +345/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="106" cx="1941.57" cy="886.40" r="6.86" fill="#ec4899" stroke="#ffffff" stroke-width="2.20" opacity="0.9500" data-sp-name="m106" pointer-events="all"><title>FeurKing (feur25)
refactor: clean up sunburst chart rendering
April 8, 2026 · +158/-176</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="107" cx="1902.05" cy="954.73" r="6.86" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.20" opacity="0.9500" data-sp-name="m107" pointer-events="all"><title>FeurKing (feur25)
v2.3.3: zero-copy HTML, PyList lazy extraction, scatter 84x plotly at 1M, histogram 25x plotly at 1M
April 10, 2026 · +240/-94</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="108" cx="1946.03" cy="953.12" r="6.84" fill="#ec4899" stroke="#ffffff" stroke-width="2.19" opacity="0.9500" data-sp-name="m108" pointer-events="all"><title>FeurKing (feur25)
refactor: deduplicate SVG scaffolding across all chart renderers
April 9, 2026 · +50/-271</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="109" cx="1962.63" cy="924.56" r="6.83" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.19" opacity="0.9500" data-sp-name="m109" pointer-events="all"><title>FeurKing (feur25)
feat: upgrade 3D Canvas engine to v2 premium visuals
April 8, 2026 · +236/-81</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="110" cx="1877.75" cy="933.99" r="6.74" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.16" opacity="0.9500" data-sp-name="m110" pointer-events="all"><title>FeurKing (feur25)
3D engine: relief/thickness for KDE/ridgeline/radar, auto-rotate, keyboard, momentum, pan + 2D: legend toggle rescales bars/rects, data-sp attr
April 9, 2026 · +200/-63</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="111" cx="1911.11" cy="875.45" r="6.63" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.12" opacity="0.9500" data-sp-name="m111" pointer-events="all"><title>FeurKing (feur25)
feat: v2.3.8 — statistical/_3d/ module, globe world map, 3D relief/navigation enhancements
April 10, 2026 · +180/-28</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="112" cx="1885.79" cy="891.67" r="6.63" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.12" opacity="0.9500" data-sp-name="m112" pointer-events="all"><title>FeurKing (feur25)
pandas/numpy auto-convert, build_grid, build_slideshow, export_svg, export_png, styling helpers (no_title, no_legend, set_font_size, scale)
April 10, 2026 · +206/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="113" cx="1968.38" cy="909.32" r="6.58" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.11" opacity="0.9500" data-sp-name="m113" pointer-events="all"><title>FeurKing (feur25)
feat: wire sort_order and fix series_names across all charts
April 11, 2026 · +124/-61</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="114" cx="1936.65" cy="966.42" r="6.55" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.10" opacity="0.9500" data-sp-name="m114" pointer-events="all"><title>FeurKing (feur25)
v2.3.6: full customization - inject_css, inject_js, axes toggle, grid default off
April 10, 2026 · +108/-64</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="115" cx="1912.06" cy="967.57" r="6.53" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.09" opacity="0.9500" data-sp-name="m115" pointer-events="all"><title>FeurKing (feur25)
perf: optimize 3D engine v2.2.1 - glow only on selected point
April 9, 2026 · +86/-79</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="116" cx="1876.90" cy="904.95" r="6.47" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.07" opacity="0.9500" data-sp-name="m116" pointer-events="all"><title>FeurKing (feur25)
feat: universal show_labels(labels, colors) + radar series_names optional (v2.3.19)
April 11, 2026 · +95/-44</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="117" cx="1957.74" cy="887.20" r="6.45" fill="#ec4899" stroke="#ffffff" stroke-width="2.06" opacity="0.9500" data-sp-name="m117" pointer-events="all"><title>FeurKing (feur25)
refactor: add sorted&lt;T&gt; helper, simplify all idx.iter().map patterns
April 11, 2026 · +55/-75</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="118" cx="1933.58" cy="872.34" r="6.44" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.06" opacity="0.9500" data-sp-name="m118" pointer-events="all"><title>FeurKing (feur25)
feat: redesign 3D Canvas engine with premium dark-theme visuals
April 8, 2026 · +94/-32</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="119" cx="1962.02" cy="950.92" r="6.42" fill="#ec4899" stroke="#ffffff" stroke-width="2.05" opacity="0.9500" data-sp-name="m119" pointer-events="all"><title>FeurKing (feur25)
feat: always-on label button on every chart with position picker and dismiss/reset
April 11, 2026 · +53/-65</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="120" cx="1885.96" cy="954.29" r="6.36" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.03" opacity="0.9500" data-sp-name="m120" pointer-events="all"><title>FeurKing (feur25)
feat: modular submodule imports (charts, stats, geo, three_d, engine)
April 9, 2026 · +72/-26</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="121" cx="1971.02" cy="938.19" r="6.29" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.01" opacity="0.9500" data-sp-name="m121" pointer-events="all"><title>FeurKing (feur25)
feat: show_labels overlay with position control + set_frame background for all charts
April 11, 2026 · +77/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="122" cx="1868.94" cy="920.79" r="6.25" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.00" opacity="0.9500" data-sp-name="m122" pointer-events="all"><title>FeurKing (feur25)
v2.3.5: ridgeline 12x faster, KDE 3.5x faster - fix &amp;PyAny lazy extraction + adaptive subsampling
April 10, 2026 · +38/-28</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="123" cx="1895.40" cy="874.54" r="6.22" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.99" opacity="0.9500" data-sp-name="m123" pointer-events="all"><title>FeurKing (feur25)
feat: plot unified &amp; visual polish
April 8, 2026 · +30/-29</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="124" cx="1950.71" cy="873.55" r="6.03" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.93" opacity="0.9500" data-sp-name="m124" pointer-events="all"><title>FeurKing (feur25)
feat: add apply_bg() helper and CSS hover/entry animations for 2D charts
April 8, 2026 · +18/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="125" cx="1580.21" cy="920.07" r="20.17" fill="#ec4899" stroke="#ffffff" stroke-width="6.45" opacity="0.9500" data-sp-name="m125" pointer-events="all"><title>FeurKing (feur25)
feat(previews): switch to iframe approach — 55 standalone chart HTMLs in docs/previews/
April 14, 2026 · +28497/-28541</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="126" cx="1619.22" cy="920.07" r="15.96" fill="#2dd4bf" stroke="#ffffff" stroke-width="5.11" opacity="0.9500" data-sp-name="m126" pointer-events="all"><title>FeurKing (feur25)
fix(previews): srcdoc inline + eager image loading in hover tooltips
April 14, 2026 · +28483/-114</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="127" cx="1603.69" cy="951.20" r="15.95" fill="#ec4899" stroke="#ffffff" stroke-width="5.10" opacity="0.9500" data-sp-name="m127" pointer-events="all"><title>FeurKing (feur25)
fix(previews): revert to clean iframe src — no HTML blobs in .md files
April 14, 2026 · +78/-28444</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="128" cx="1603.69" cy="888.96" r="15.93" fill="#2dd4bf" stroke="#ffffff" stroke-width="5.10" opacity="0.9500" data-sp-name="m128" pointer-events="all"><title>FeurKing (feur25)
feat: embed live interactive chart previews in all 55 chart docs
April 14, 2026 · +28342/-86</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="129" cx="1574.35" cy="953.19" r="10.58" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.39" opacity="0.9500" data-sp-name="m129" pointer-events="all"><title>FeurKing (feur25)
feat: ML registry system + fix LinearSVR + optimize PCA + parallel scaling
April 17, 2026 · +6368/-22</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="130" cx="1574.48" cy="887.05" r="10.47" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.35" opacity="0.9500" data-sp-name="m130" pointer-events="all"><title>FeurKing (feur25)
docs: add complete bilingual mdBook documentation site
April 13, 2026 · +5736/-357</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="131" cx="1554.59" cy="899.24" r="9.98" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.19" opacity="0.9500" data-sp-name="m131" pointer-events="all"><title>FeurKing (feur25)
feat: Python/JS/TS tabs in all 57 chart docs + quickstart; WASM bindings; introduction.md tab style
April 15, 2026 · +4513/-372</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="132" cx="1554.63" cy="940.75" r="9.85" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.15" opacity="0.9500" data-sp-name="m132" pointer-events="all"><title>FeurKing (feur25)
docs: fr traduction
April 17, 2026 · +4350/-248</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="133" cx="1548.27" cy="920.06" r="8.90" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.85" opacity="0.9500" data-sp-name="m133" pointer-events="all"><title>FeurKing (feur25)
docs: ml documentation features
April 17, 2026 · +2491/-215</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="134" cx="1534.04" cy="934.79" r="8.71" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.79" opacity="0.9500" data-sp-name="m134" pointer-events="all"><title>FeurKing (feur25)
docs: fr algo added
April 17, 2026 · +2147/-244</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="135" cx="1533.99" cy="905.44" r="8.65" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.77" opacity="0.9500" data-sp-name="m135" pointer-events="all"><title>FeurKing (feur25)
feat: upgrade speed of all ml algo
April 19, 2026 · +1446/-851</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="136" cx="1554.42" cy="961.69" r="8.21" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.63" opacity="0.9500" data-sp-name="m136" pointer-events="all"><title>FeurKing (feur25)
docs: fr content set
April 17, 2026 · +1607/-36</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="137" cx="1554.98" cy="878.42" r="7.97" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.55" opacity="0.9500" data-sp-name="m137" pointer-events="all"><title>FeurKing (feur25)
feat: dark-theme previews, layout fix, hover examples, chart methods
April 14, 2026 · +1091/-251</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="138" cx="1585.84" cy="869.12" r="7.88" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.52" opacity="0.9500" data-sp-name="m138" pointer-events="all"><title>FeurKing (feur25)
perf: optimize SGD (shuffled buffer + per-sample lr), LinearSVC (primal Newton), AdaBoost (SAMME), KNN (heap brute force), SVM (cache-friendly CD)
April 17, 2026 · +881/-357</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="139" cx="1585.93" cy="970.87" r="7.67" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.45" opacity="0.9500" data-sp-name="m139" pointer-events="all"><title>FeurKing (feur25)
feat: K-Means clustering (v2.3.58) — kmeans++, parallel, mini-batch, SIMD-friendly
April 16, 2026 · +1004/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="140" cx="1538.40" cy="886.96" r="7.47" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.39" opacity="0.9500" data-sp-name="m140" pointer-events="all"><title>FeurKing (feur25)
feat: ultra-fast O(n) DBSCAN with cell-level core detection and atomic Union-Find
April 13, 2026 · +773/-26</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="141" cx="1537.81" cy="953.46" r="7.45" fill="#ec4899" stroke="#ffffff" stroke-width="2.39" opacity="0.9500" data-sp-name="m141" pointer-events="all"><title>FeurKing (feur25)
docs: remove all French text from 56+ files, add conda/uv install instructions
April 13, 2026 · +341/-447</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="142" cx="1629.05" cy="895.71" r="7.43" fill="#ec4899" stroke="#ffffff" stroke-width="2.38" opacity="0.9500" data-sp-name="m142" pointer-events="all"><title>FeurKing (feur25)
refactor: alias map in registry, remove wrapper fns from lib.rs, v2.3.56
April 15, 2026 · +290/-477</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="143" cx="1628.92" cy="944.36" r="7.31" fill="#ec4899" stroke="#ffffff" stroke-width="2.34" opacity="0.9500" data-sp-name="m143" pointer-events="all"><title>FeurKing (feur25)
refactor: kmeans.rs — chart_config! macro, condensed algorithm, cleaner render sig
April 16, 2026 · +230/-431</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="144" cx="1568.37" cy="973.53" r="7.21" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.31" opacity="0.9500" data-sp-name="m144" pointer-events="all"><title>FeurKing (feur25)
refactor: replace Python gen scripts with Rust binaries in tools/
April 13, 2026 · +298/-281</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="145" cx="1568.13" cy="866.04" r="7.21" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.31" opacity="0.9500" data-sp-name="m145" pointer-events="all"><title>FeurKing (feur25)
fix(ci): replace cargo-install mdbook with pre-built binary — eliminates Rust compile, drops FORCE_NODE24 hack, fixes deploy exit 101
April 13, 2026 · +454/-123</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="146" cx="1522.34" cy="920.10" r="7.19" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.30" opacity="0.9500" data-sp-name="m146" pointer-events="all"><title>FeurKing (feur25)
feat: theme engine, matplotlib API, pandas support, seraplot.matplotlib wrapper v2.3.53
April 15, 2026 · +560/-5</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="147" cx="1602.48" cy="977.16" r="7.16" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.29" opacity="0.9500" data-sp-name="m147" pointer-events="all"><title>FeurKing (feur25)
feat(dbscan): dbscan_core_nd N-dim parallel DBSCAN (2D optimized, 3D-50D+ sort-filtered)
April 13, 2026 · +475/-64</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="148" cx="1602.62" cy="863.11" r="7.06" fill="#ec4899" stroke="#ffffff" stroke-width="2.26" opacity="0.9500" data-sp-name="m148" pointer-events="all"><title>FeurKing (feur25)
docs: honest benchmark + slideshows, clean intro, compiled gen tools
April 15, 2026 · +211/-256</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="149" cx="1627.36" cy="961.43" r="6.95" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.22" opacity="0.9500" data-sp-name="m149" pointer-events="all"><title>FeurKing (feur25)
fix: use snake_case names in JS/TS docs (sp.build_bar_chart not buildBarChart)
April 15, 2026 · +217/-170</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="150" cx="1641.60" cy="932.85" r="6.93" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.22" opacity="0.9500" data-sp-name="m150" pointer-events="all"><title>FeurKing (feur25)
docs: quickstart.md fix
April 17, 2026 · +320/-58</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="151" cx="1627.21" cy="878.62" r="6.88" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.20" opacity="0.9500" data-sp-name="m151" pointer-events="all"><title>FeurKing (feur25)
fix(previews): strip body styles, inject logo into all hover tooltips
April 14, 2026 · +230/-113</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="152" cx="1641.59" cy="907.43" r="6.85" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.19" opacity="0.9500" data-sp-name="m152" pointer-events="all"><title>FeurKing (feur25)
perf: weighted AdaBoost, zero-copy Ridge/OLS, parallel ElasticNet/logistic, row-major mat_t_y, KNN dim-aware ball tree
April 17, 2026 · +275/-54</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="153" cx="1539.53" cy="869.81" r="6.84" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.19" opacity="0.9500" data-sp-name="m153" pointer-events="all"><title>FeurKing (feur25)
docs: fix BOM+French in all files, add live chart previews via gen_previews.py, update CI
April 13, 2026 · +247/-75</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="154" cx="1521.94" cy="891.67" r="6.77" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.17" opacity="0.9500" data-sp-name="m154" pointer-events="all"><title>FeurKing (feur25)
feat: sp.config() global + chain methods (font, crosshair, zoom, animation, responsive, export_button, opacity, margin, border_radius) v2.3.57
April 15, 2026 · +272/-9</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="155" cx="1521.56" cy="948.22" r="6.74" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.16" opacity="0.9500" data-sp-name="m155" pointer-events="all"><title>FeurKing (feur25)
fix(previews): strip HTML document wrapper to fix nav arrow positioning
April 14, 2026 · +152/-111</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="156" cx="1538.93" cy="970.49" r="6.74" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.16" opacity="0.9500" data-sp-name="m156" pointer-events="all"><title>FeurKing (feur25)
fix: alias tuple registry + docs typography and tab code layout
April 15, 2026 · +132/-130</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="157" cx="1552.61" cy="979.44" r="6.73" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.15" opacity="0.9500" data-sp-name="m157" pointer-events="all"><title>FeurKing (feur25)
fix: resolve BOM corruption, Pages deployment, and auto-generate API index
April 13, 2026 · +180/-80</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="158" cx="1552.57" cy="859.97" r="6.62" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.12" opacity="0.9500" data-sp-name="m158" pointer-events="all"><title>FeurKing (feur25)
docs: replace &#x27;vs alternatives&#x27; with comprehensive &#x27;Pourquoi SeraPlot&#x27; section — full customization, media hover, cross-language, throughput, exclusive charts, zero deps
April 13, 2026 · +135/-67</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="159" cx="1578.88" cy="986.48" r="6.58" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.11" opacity="0.9500" data-sp-name="m159" pointer-events="all"><title>FeurKing (feur25)
feat: set/reset_global_background for JS/TS; npm 2.3.51 with WASM; update docs
April 15, 2026 · +142/-45</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="160" cx="1578.82" cy="853.32" r="6.53" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.09" opacity="0.9500" data-sp-name="m160" pointer-events="all"><title>FeurKing (feur25)
docs: conversion-optimized introduction — magic moment, switch block, use-case grid
April 15, 2026 · +114/-47</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="161" cx="1618.95" cy="975.44" r="6.51" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.08" opacity="0.9500" data-sp-name="m161" pointer-events="all"><title>FeurKing (feur25)
docs: rewrite introduction with visual bar charts and honest architecture explanation
April 13, 2026 · +151/-5</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="162" cx="1619.00" cy="864.58" r="6.50" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.08" opacity="0.9500" data-sp-name="m162" pointer-events="all"><title>FeurKing (feur25)
docs: restore tab switching UI for comparison sections
April 15, 2026 · +77/-75</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="163" cx="1514.08" cy="905.75" r="6.48" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.07" opacity="0.9500" data-sp-name="m163" pointer-events="all"><title>FeurKing (feur25)
docs: remove all pictograms, rewrite introduction with real benchmarks, improve installation and DBSCAN pages
April 13, 2026 · +117/-25</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="164" cx="1513.73" cy="934.20" r="6.45" fill="#1e3a8a" stroke="#ffffff" stroke-width="2.06" opacity="0.9500" data-sp-name="m164" pointer-events="all"><title>FeurKing (feur25)
fix(previews): fix double-brace CSS bug — transparent bg and dark theme now apply correctly
April 14, 2026 · +65/-65</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="165" cx="1644.96" cy="948.76" r="6.45" fill="#ec4899" stroke="#ffffff" stroke-width="2.06" opacity="0.9500" data-sp-name="m165" pointer-events="all"><title>FeurKing (feur25)
feat: collapsible sidebar — nest 2D/3D/Map charts under foldable parents
April 13, 2026 · +62/-67</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="166" cx="1642.05" cy="885.13" r="6.45" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.06" opacity="0.9500" data-sp-name="m166" pointer-events="all"><title>FeurKing (feur25)
docs: intro rewrite — install hook, 3-tab code comparison, API deploy tabs, remove method comments
April 14, 2026 · +119/-10</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="167" cx="1524.53" cy="875.80" r="6.43" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.06" opacity="0.9500" data-sp-name="m167" pointer-events="all"><title>FeurKing (feur25)
docs: K-Means benchmark OpenFoodFacts — 1.79M pts real-world comparison
April 16, 2026 · +122/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="168" cx="1524.33" cy="963.97" r="6.37" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.04" opacity="0.9500" data-sp-name="m168" pointer-events="all"><title>FeurKing (feur25)
feat: big data algo updated
April 17, 2026 · +62/-41</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="169" cx="1651.52" cy="920.09" r="6.35" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.03" opacity="0.9500" data-sp-name="m169" pointer-events="all"><title>FeurKing (feur25)
docs: sp.config() global + chainable methods in chart-methods.md
April 15, 2026 · +97/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="170" cx="1594.04" cy="849.26" r="6.34" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.03" opacity="0.9500" data-sp-name="m170" pointer-events="all"><title>FeurKing (feur25)
feat: K-Means clustering (v2.3.58) — kmeans++, parallel, mini-batch, SIMD-friendly
April 16, 2026 · +94/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="171" cx="1593.96" cy="991.13" r="6.32" fill="#ec4899" stroke="#ffffff" stroke-width="2.02" opacity="0.9500" data-sp-name="m171" pointer-events="all"><title>FeurKing (feur25)
fix(hover): loading=eager in source + strip comments from gen_previews
April 14, 2026 · +25/-62</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="172" cx="1563.73" cy="990.80" r="6.29" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.01" opacity="0.9500" data-sp-name="m172" pointer-events="all"><title>FeurKing (feur25)
fix: add index pages for 2D/3D/Map sections, fix duplicate file entries in SUMMARY.md
April 13, 2026 · +73/-3</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="173" cx="1563.79" cy="848.89" r="6.26" fill="#1e3a8a" stroke="#ffffff" stroke-width="2.00" opacity="0.9500" data-sp-name="m173" pointer-events="all"><title>FeurKing (feur25)
fix: update logo URL to seraplot-documentation repo in all previews and md examples
April 14, 2026 · +35/-35</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="174" cx="1506.09" cy="919.11" r="6.21" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.99" opacity="0.9500" data-sp-name="m174" pointer-events="all"><title>FeurKing (feur25)
perf(3d): WebGL GPU scatter renderer — single draw call replaces 120k Canvas2D ops/frame
April 13, 2026 · +54/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="175" cx="1652.89" cy="896.22" r="6.18" fill="#ec4899" stroke="#ffffff" stroke-width="1.98" opacity="0.9500" data-sp-name="m175" pointer-events="all"><title>FeurKing (feur25)
fix: js/ts call methods
April 15, 2026 · +12/-37</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="176" cx="1612.56" cy="850.44" r="6.16" fill="#ec4899" stroke="#ffffff" stroke-width="1.97" opacity="0.9500" data-sp-name="m176" pointer-events="all"><title>FeurKing (feur25)
bench: accurate 6000x numbers — pre-generated data, no Python noise
April 15, 2026 · +19/-25</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="177" cx="1643.10" cy="964.12" r="6.15" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.97" opacity="0.9500" data-sp-name="m177" pointer-events="all"><title>FeurKing (feur25)
fix(css): full-width layout — force 100pct at every layer, remove right white border
April 14, 2026 · +36/-5</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="178" cx="1612.74" cy="989.65" r="6.12" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.96" opacity="0.9500" data-sp-name="m178" pointer-events="all"><title>FeurKing (feur25)
docs: add hide_grid, no_y_axis, no_axes sections; add doc link to README; bump to 2.3.48
April 14, 2026 · +31/-4</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="179" cx="1634.48" cy="864.54" r="6.09" fill="#ec4899" stroke="#ffffff" stroke-width="1.95" opacity="0.9500" data-sp-name="m179" pointer-events="all"><title>FeurKing (feur25)
fix(css): revert aggressive layout overrides — only widen max-width variable
April 14, 2026 · +3/-27</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="180" cx="1634.36" cy="976.40" r="6.05" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.94" opacity="0.9500" data-sp-name="m180" pointer-events="all"><title>FeurKing (feur25)
fix(ci): improve mdbook binary installation with error checking, add build output validation
April 13, 2026 · +21/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="181" cx="1538.50" cy="986.09" r="5.99" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.92" opacity="0.9500" data-sp-name="m181" pointer-events="all"><title>FeurKing (feur25)
fix: code block scrollbar positioning — prevent middle scrollbar spawn
April 15, 2026 · +7/-7</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="182" cx="1538.22" cy="854.17" r="5.98" fill="#ec4899" stroke="#ffffff" stroke-width="1.91" opacity="0.9500" data-sp-name="m182" pointer-events="all"><title>FeurKing (feur25)
docs: installation reset content
April 15, 2026 · +0/-13</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="183" cx="1656.27" cy="938.54" r="5.92" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.89" opacity="0.9500" data-sp-name="m183" pointer-events="all"><title>FeurKing (feur25)
fix(css): shrink nav-chapter arrows min-width
April 14, 2026 · +6/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="184" cx="1506.41" cy="892.55" r="5.91" fill="#ec4899" stroke="#ffffff" stroke-width="1.89" opacity="0.9500" data-sp-name="m184" pointer-events="all"><title>FeurKing (feur25)
feat: dbscan feature
April 13, 2026 · +0/-6</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="185" cx="1506.06" cy="947.36" r="5.91" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.89" opacity="0.9500" data-sp-name="m185" pointer-events="all"><title>FeurKing (feur25)
fix: remove duplicate file entries in SUMMARY.md — parent sections now plaintext, no links
April 13, 2026 · +3/-3</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="186" cx="1525.50" cy="979.09" r="5.91" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.89" opacity="0.9500" data-sp-name="m186" pointer-events="all"><title>FeurKing (feur25)
fix: make parent chart sections links to first child — fixes mdBook nested chapters parsing
April 13, 2026 · +3/-3</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="187" cx="1524.93" cy="860.59" r="5.91" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.89" opacity="0.9500" data-sp-name="m187" pointer-events="all"><title>FeurKing (feur25)
fix: Cargo.toml lto=thin, codegen-units=1 for optimization
April 16, 2026 · +4/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="188" cx="1582.83" cy="1001.33" r="5.89" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.89" opacity="0.9500" data-sp-name="m188" pointer-events="all"><title>FeurKing (feur25)
docs: space between each langage
April 14, 2026 · +5/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="189" cx="1583.25" cy="838.67" r="5.89" fill="#ec4899" stroke="#ffffff" stroke-width="1.89" opacity="0.9500" data-sp-name="m189" pointer-events="all"><title>FeurKing (feur25)
fix: remove blank lines in pre/code blocks breaking mdBook HTML parsing
April 14, 2026 · +0/-5</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="190" cx="1549.40" cy="844.56" r="5.88" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.88" opacity="0.9500" data-sp-name="m190" pointer-events="all"><title>FeurKing (feur25)
fix(ci): make seraplot pip install non-fatal — gen_previews handles missing package gracefully
April 13, 2026 · +2/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="191" cx="1549.56" cy="995.82" r="5.86" fill="#ec4899" stroke="#ffffff" stroke-width="1.88" opacity="0.9500" data-sp-name="m191" pointer-events="all"><title>FeurKing (feur25)
ci: remove Pages auto-enablement, use Node.js 24 for actions
April 13, 2026 · +1/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="192" cx="1661.25" cy="908.56" r="5.85" fill="#ec4899" stroke="#ffffff" stroke-width="1.87" opacity="0.9500" data-sp-name="m192" pointer-events="all"><title>FeurKing (feur25)
fix(css): restore auto margins on content main, drop left-align that clipped text
April 14, 2026 · +0/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="193" cx="1509.58" cy="878.27" r="5.85" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.87" opacity="0.9500" data-sp-name="m193" pointer-events="all"><title>FeurKing (feur25)
fix: ref logo image
April 14, 2026 · +1/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="194" cx="1509.45" cy="961.57" r="5.82" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.86" opacity="0.9500" data-sp-name="m194" pointer-events="all"><title>FeurKing (feur25)
fix(ci): add FORCE_JAVASCRIPT_ACTIONS_TO_NODE24=true — fixes deploy-pages exit 101 on Node 20 runner
April 13, 2026 · +1/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="195" cx="1498.73" cy="932.08" r="5.82" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.86" opacity="0.9500" data-sp-name="m195" pointer-events="all"><title>FeurKing (feur25)
benchmark: Open Food Facts — 1.79M products, 7D nutritional clustering
April 16, 2026 · +1/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="196" cx="1237.66" cy="922.58" r="23.20" fill="#2dd4bf" stroke="#ffffff" stroke-width="7.42" opacity="0.9500" data-sp-name="m196" pointer-events="all"><title>FeurKing (feur25)
docs: complete FR mirrors (chart-methods, scatter3d, dbscan, kmeans), restructure SUMMARY config groups, remove tab system from lang-switcher
April 23, 2026 · +103619/-232</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="197" cx="1286.60" cy="922.58" r="23.09" fill="#ec4899" stroke="#ffffff" stroke-width="7.39" opacity="0.9500" data-sp-name="m197" pointer-events="all"><title>FeurKing (feur25)
fix(docs): remove leftover tab system in lang-switcher; ignore book/ build output
April 23, 2026 · +75/-102455</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="198" cx="1262.24" cy="964.36" r="22.62" fill="#2dd4bf" stroke="#ffffff" stroke-width="7.24" opacity="0.9500" data-sp-name="m198" pointer-events="all"><title>FeurKing (feur25)
feat: grid search method
April 20, 2026 · +96369/-886</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="199" cx="1262.24" cy="881.00" r="22.45" fill="#ec4899" stroke="#ffffff" stroke-width="7.18" opacity="0.9500" data-sp-name="m199" pointer-events="all"><title>FeurKing (feur25)
refractor: book directory delete permantly
April 21, 2026 · +0/-95290</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="200" cx="1223.63" cy="959.50" r="13.65" fill="#ec4899" stroke="#ffffff" stroke-width="4.37" opacity="0.9500" data-sp-name="m200" pointer-events="all"><title>FeurKing (feur25)
docs: style updated
April 21, 2026 · +10140/-12428</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="201" cx="1226.18" cy="887.07" r="11.47" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.67" opacity="0.9500" data-sp-name="m201" pointer-events="all"><title>FeurKing (feur25)
feat(docs): rich descriptions + 8-language examples on all 33 2D charts
April 26, 2026 · +8980/-3360</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="202" cx="1205.82" cy="939.73" r="10.32" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.30" opacity="0.9500" data-sp-name="m202" pointer-events="all"><title>FeurKing (feur25)
feat: framework registered system update for all langage
April 21, 2026 · +4795/-3349</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="203" cx="1202.92" cy="917.72" r="9.23" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.95" opacity="0.9500" data-sp-name="m203" pointer-events="all"><title>FeurKing (feur25)
docs: algo math explained
April 20, 2026 · +4002/-1000</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="204" cx="1206.72" cy="898.01" r="8.20" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.62" opacity="0.9500" data-sp-name="m204" pointer-events="all"><title>FeurKing (feur25)
feat(framework): export, streaming, ML persistence, native.rs cleanup (2.3.84)
April 23, 2026 · +2127/-586</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="205" cx="1188.09" cy="929.90" r="7.31" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.34" opacity="0.9500" data-sp-name="m205" pointer-events="all"><title>FeurKing (feur25)
feat: classification - regression - clustering metrics &amp; preprocessing transorformers added
April 25, 2026 · +1301/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="206" cx="1189.78" cy="903.99" r="7.12" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.28" opacity="0.9500" data-sp-name="m206" pointer-events="all"><title>FeurKing (feur25)
docs(ml): add advanced metrics (classification, regression, clustering) and preprocessing transformers
April 25, 2026 · +1074/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="207" cx="1200.40" cy="958.88" r="6.93" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.22" opacity="0.9500" data-sp-name="m207" pointer-events="all"><title>FeurKing (feur25)
feat(ml): IsolationForest, permutation_importance, stratified/group KFold + cross-lang JSON dispatchers and bilingual docs
April 25, 2026 · +831/-32</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="208" cx="1206.27" cy="880.24" r="6.93" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.22" opacity="0.9500" data-sp-name="m208" pointer-events="all"><title>FeurKing (feur25)
feat: task tracking in native framework
April 20, 2026 · +792/-61</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="209" cx="1233.35" cy="867.34" r="6.87" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.20" opacity="0.9500" data-sp-name="m209" pointer-events="all"><title>FeurKing (feur25)
feat: gridsearch speed response more effeciant: lasso &amp; elasticnet updated
April 20, 2026 · +771/-20</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="210" cx="1187.27" cy="946.68" r="6.85" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.19" opacity="0.9500" data-sp-name="m210" pointer-events="all"><title>FeurKing (feur25)
feat(docs): PiP gif + install switches + improved support/install pages
April 26, 2026 · +591/-180</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="211" cx="1234.28" cy="979.92" r="6.73" fill="#ec4899" stroke="#ffffff" stroke-width="2.15" opacity="0.9500" data-sp-name="m211" pointer-events="all"><title>FeurKing (feur25)
docs: add themes page with full color table and swatches (EN + FR)
April 24, 2026 · +283/-378</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="212" cx="1191.93" cy="887.75" r="6.61" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.11" opacity="0.9500" data-sp-name="m212" pointer-events="all"><title>FeurKing (feur25)
feat: Gram matrix precomputation &amp; KNN distance cache
April 20, 2026 · +523/-29</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="213" cx="1217.24" cy="868.40" r="6.57" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.10" opacity="0.9500" data-sp-name="m213" pointer-events="all"><title>FeurKing (feur25)
docs: remake it style; auto-detects any chart page that has &#x27;## Paramaters&#x27; heading
April 26, 2026 · +516/-3</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="214" cx="1178.94" cy="916.17" r="6.54" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.09" opacity="0.9500" data-sp-name="m214" pointer-events="all"><title>FeurKing (feur25)
docs: vscode extension updated (added a short tutorial gif)
April 26, 2026 · +249/-244</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="215" cx="1205.99" cy="973.98" r="6.52" fill="#ec4899" stroke="#ffffff" stroke-width="2.09" opacity="0.9500" data-sp-name="m215" pointer-events="all"><title>FeurKing (feur25)
fix: wrap display math in &lt;div&gt; to prevent Markdown parser from eating LaTeX
April 24, 2026 · +196/-283</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="216" cx="1292.24" cy="890.86" r="6.48" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.07" opacity="0.9500" data-sp-name="m216" pointer-events="all"><title>FeurKing (feur25)
docs: bilingual EN/FR pages for 2.3.85 features
April 23, 2026 · +446/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="217" cx="1292.33" cy="954.27" r="6.46" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.07" opacity="0.9500" data-sp-name="m217" pointer-events="all"><title>FeurKing (feur25)
feat(docs): page-level Code/Algo tabs + aliases in all 52 chart docs
April 24, 2026 · +383/-54</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="218" cx="1218.75" cy="983.00" r="6.45" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.06" opacity="0.9500" data-sp-name="m218" pointer-events="all"><title>FeurKing (feur25)
docs: Extracts Signature / Aliases / Parameters / Returns from both .lang-en and .lang-fr
April 26, 2026 · +251/-175</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="219" cx="1173.92" cy="938.06" r="6.39" fill="#ec4899" stroke="#ffffff" stroke-width="2.05" opacity="0.9500" data-sp-name="m219" pointer-events="all"><title>FeurKing (feur25)
docs(introduction): file complated
April 24, 2026 · +19/-367</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="220" cx="1184.88" cy="962.31" r="6.31" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.02" opacity="0.9500" data-sp-name="m220" pointer-events="all"><title>FeurKing (feur25)
feat(docs): collapsible sidebar sections with fold support
April 24, 2026 · +186/-146</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="221" cx="1177.64" cy="893.62" r="6.19" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.98" opacity="0.9500" data-sp-name="m221" pointer-events="all"><title>FeurKing (feur25)
docs(ml): add missing Algorithmic Functioning sections to DBSCAN and K-Means docs
April 23, 2026 · +253/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="222" cx="1243.87" cy="855.71" r="6.16" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.97" opacity="0.9500" data-sp-name="m222" pointer-events="all"><title>FeurKing (feur25)
feat(ml): partial_fit on scalers/encoders (Welford), Pipeline.predict_proba/score/decision_function/fit_predict/fit_transform
April 25, 2026 · +236/-3</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="223" cx="1192.66" cy="872.36" r="6.14" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.97" opacity="0.9500" data-sp-name="m223" pointer-events="all"><title>FeurKing (feur25)
docs: rewrite vscode.md with proper EN/FR divs; add About/Support page with PayPal link
April 23, 2026 · +211/-18</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="224" cx="1245.32" cy="990.81" r="6.13" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.96" opacity="0.9500" data-sp-name="m224" pointer-events="all"><title>FeurKing (feur25)
feat(bindings): cross-language JSON dispatchers (ml_metric_score, ml_metric_curve, ml_fit_transform) for new metrics and preprocessing transformers
April 25, 2026 · +220/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="225" cx="1224.15" cy="854.73" r="6.09" fill="#ec4899" stroke="#ffffff" stroke-width="1.95" opacity="0.9500" data-sp-name="m225" pointer-events="all"><title>FeurKing (feur25)
fix(css): neutralise mdBook &lt;p&gt; tags injected inside code blocks
April 26, 2026 · +62/-139</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="226" cx="1203.34" cy="861.99" r="6.09" fill="#ec4899" stroke="#ffffff" stroke-width="1.95" opacity="0.9500" data-sp-name="m226" pointer-events="all"><title>FeurKing (feur25)
fix(docs): remove leftover stacked IIFEs that wiped EN paragraphs
April 23, 2026 · +1/-199</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="227" cx="1190.89" cy="976.11" r="6.08" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.95" opacity="0.9500" data-sp-name="m227" pointer-events="all"><title>FeurKing (feur25)
feat: upgrade split &amp; cross_val scripts
April 20, 2026 · +170/-27</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="228" cx="1166.46" cy="924.93" r="6.05" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.94" opacity="0.9500" data-sp-name="m228" pointer-events="all"><title>FeurKing (feur25)
docs: reorganize sidebar, add email links and donation popup
April 24, 2026 · +158/-23</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="229" cx="1173.15" cy="953.06" r="5.97" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.91" opacity="0.9500" data-sp-name="m229" pointer-events="all"><title>FeurKing (feur25)
docs: signature tagline and broader scope for intro and getting started
April 24, 2026 · +143/-3</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="230" cx="1168.60" cy="905.22" r="5.87" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.88" opacity="0.9500" data-sp-name="m230" pointer-events="all"><title>FeurKing (feur25)
docs(tooling): add VS Code extension guide; refresh automl defaults and pickle ML note
April 23, 2026 · +104/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="231" cx="1228.75" cy="994.13" r="5.86" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.88" opacity="0.9500" data-sp-name="m231" pointer-events="all"><title>FeurKing (feur25)
docs: mojibake charactersfixed in 3 files
April 24, 2026 · +102/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="232" cx="1292.67" cy="876.01" r="5.73" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.83" opacity="0.9500" data-sp-name="m232" pointer-events="all"><title>FeurKing (feur25)
fix(automl): pipeline transformer fit signature, auto_classify scoring &amp; panic guard
April 23, 2026 · +41/-19</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="233" cx="1292.87" cy="969.09" r="5.71" fill="#ec4899" stroke="#ffffff" stroke-width="1.83" opacity="0.9500" data-sp-name="m233" pointer-events="all"><title>FeurKing (feur25)
fix(docs): remove duplicate sections in SUMMARY.md
April 24, 2026 · +6/-49</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="234" cx="1305.46" cy="897.48" r="5.65" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.81" opacity="0.9500" data-sp-name="m234" pointer-events="all"><title>FeurKing (feur25)
docs(introduction): moved &#x27;why seraplot ?&#x27; section
April 24, 2026 · +20/-20</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="235" cx="1305.53" cy="947.63" r="5.65" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.81" opacity="0.9500" data-sp-name="m235" pointer-events="all"><title>FeurKing (feur25)
docs(introduction): moved &#x27;why seraplot ?&#x27; section
April 24, 2026 · +20/-20</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="236" cx="1179.68" cy="879.30" r="5.62" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.80" opacity="0.9500" data-sp-name="m236" pointer-events="all"><title>FeurKing (feur25)
feat: cross validatation &amp; squared method add some error control
April 20, 2026 · +33/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="237" cx="1205.19" cy="988.75" r="5.62" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.80" opacity="0.9500" data-sp-name="m237" pointer-events="all"><title>FeurKing (feur25)
fix(docs): fix code block breaks + highlight all language tabs via hljs at init
April 26, 2026 · +31/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="238" cx="1257.38" cy="850.69" r="5.61" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.79" opacity="0.9500" data-sp-name="m238" pointer-events="all"><title>FeurKing (feur25)
fix: repair mojibake characters in docs (x, middot, em-dash, é)
April 24, 2026 · +15/-15</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="239" cx="1259.02" cy="995.02" r="5.55" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.78" opacity="0.9500" data-sp-name="m239" pointer-events="all"><title>FeurKing (feur25)
style: docs title between each sections
April 24, 2026 · +20/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="240" cx="1287.18" cy="863.22" r="5.53" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.77" opacity="0.9500" data-sp-name="m240" pointer-events="all"><title>FeurKing (feur25)
fix(panel): capture outerHTML before hiding, add retourne, fix hljs
April 26, 2026 · +12/-5</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="241" cx="1287.55" cy="981.91" r="5.52" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.77" opacity="0.9500" data-sp-name="m241" pointer-events="all"><title>FeurKing (feur25)
fix(css): add padding + overflow-x to .sp-tc pre for all tab code blocks
April 26, 2026 · +15/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="242" cx="1210.77" cy="849.85" r="5.50" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.76" opacity="0.9500" data-sp-name="m242" pointer-events="all"><title>FeurKing (feur25)
docs: summary grouped sidebar now has 7 top-level sections
April 24, 2026 · +8/-4</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="243" cx="1234.47" cy="844.93" r="5.50" fill="#ec4899" stroke="#ffffff" stroke-width="1.76" opacity="0.9500" data-sp-name="m243" pointer-events="all"><title>FeurKing (feur25)
style: docs summary, sub section remake it
April 24, 2026 · +5/-7</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="244" cx="1304.57" cy="883.08" r="5.46" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.75" opacity="0.9500" data-sp-name="m244" pointer-events="all"><title>FeurKing (feur25)
fix: replace left placement to right for gif component
April 26, 2026 · +4/-4</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="245" cx="1304.69" cy="961.96" r="5.44" fill="#ec4899" stroke="#ffffff" stroke-width="1.74" opacity="0.9500" data-sp-name="m245" pointer-events="all"><title>FeurKing (feur25)
fix(docs): remove example subheadings in hbar, move PiP gif to bottom-right
April 26, 2026 · +1/-5</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="246" cx="1314.17" cy="908.08" r="5.41" fill="#ec4899" stroke="#ffffff" stroke-width="1.73" opacity="0.9500" data-sp-name="m246" pointer-events="all"><title>FeurKing (feur25)
fix(docs): remove duplicate &#x27;ml/evaluation-index.md&#x27;
April 24, 2026 · +0/-4</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="247" cx="1314.17" cy="937.01" r="5.38" fill="#ec4899" stroke="#ffffff" stroke-width="1.72" opacity="0.9500" data-sp-name="m247" pointer-events="all"><title>FeurKing (feur25)
fix: remove security div text in support.md
April 26, 2026 · +0/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="248" cx="1270.95" cy="851.82" r="5.36" fill="#ec4899" stroke="#ffffff" stroke-width="1.71" opacity="0.9500" data-sp-name="m248" pointer-events="all"><title>FeurKing (feur25)
fix(docs): remove duplicate &#x27;charts/2d/scatter.md&#x27;
April 24, 2026 · +0/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="249" cx="900.75" cy="919.92" r="11.31" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.62" opacity="0.9500" data-sp-name="m249" pointer-events="all"><title>FeurKing (feur25)
feat: box plots variant - doc updated - add some new heatmap variant
May 2, 2026 · +5755/-2698</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="250" cx="924.80" cy="919.92" r="9.86" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.16" opacity="0.9500" data-sp-name="m250" pointer-events="all"><title>FeurKing (feur25)
histogram: add 7 variants (basic/horizontal/normalized/cumulative/stacked/overlay/step) + previews + EN/FR filing cabinet; merge overlay; cleanup desc+signature card from bubble &amp; scatter
May 1, 2026 · +3358/-1267</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="251" cx="914.16" cy="939.62" r="9.65" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.09" opacity="0.9500" data-sp-name="m251" pointer-events="all"><title>FeurKing (feur25)
feat(heatmap): 7-variant filing-cabinet family + KDE curve in histogram normalized (v2.4.10)
May 1, 2026 · +3652/-496</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="252" cx="914.15" cy="900.39" r="9.51" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.04" opacity="0.9500" data-sp-name="m252" pointer-events="all"><title>FeurKing (feur25)
scatter: add 6 variants (basic/categorical/gradient/symbols/labeled/regression) + previews + EN/FR filing cabinet
April 30, 2026 · +3568/-287</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="253" cx="892.52" cy="941.85" r="9.23" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.95" opacity="0.9500" data-sp-name="m253" pointer-events="all"><title>FeurKing (feur25)
docs: removed vertical bars card &amp; add fr languages tabs
April 28, 2026 · +2365/-942</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="254" cx="878.60" cy="926.20" r="8.83" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.83" opacity="0.9500" data-sp-name="m254" pointer-events="all"><title>FeurKing (feur25)
docs: bar+line unified family pages with variant selector, remove bar-charts.md
April 27, 2026 · +1499/-1091</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="255" cx="893.06" cy="898.24" r="8.82" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.82" opacity="0.9500" data-sp-name="m255" pointer-events="all"><title>FeurKing (feur25)
feat: variant pie chart &amp; rewrok docs
May 1, 2026 · +2249/-321</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="256" cx="874.20" cy="906.20" r="8.77" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.81" opacity="0.9500" data-sp-name="m256" pointer-events="all"><title>FeurKing (feur25)
docs: violin review plot render html set
May 2, 2026 · +2419/-64</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="257" cx="872.02" cy="945.54" r="8.73" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.79" opacity="0.9500" data-sp-name="m257" pointer-events="all"><title>FeurKing (feur25)
docs: per-variant line previews clear summary
April 28, 2026 · +2327/-91</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="258" cx="904.73" cy="881.67" r="8.57" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.74" opacity="0.9500" data-sp-name="m258" pointer-events="all"><title>FeurKing (feur25)
bubble: add 6 variant previews + French filing cabinet
April 30, 2026 · +2166/-4</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="259" cx="904.76" cy="958.43" r="8.51" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.72" opacity="0.9500" data-sp-name="m259" pointer-events="all"><title>FeurKing (feur25)
feat: bar+line families with plot_family! inheritance macro, split per-variant files (basic/grouped/stacked/relative/grouped_stacked/marimekko/pictogram/multicategory for bar; basic/multi/stepped/spline/filled/sparkline/dashed/connected_scatter/gapped for line), v2.4.2
April 27, 2026 · +2071/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="260" cx="934.91" cy="901.36" r="8.39" fill="#ec4899" stroke="#ffffff" stroke-width="2.69" opacity="0.9500" data-sp-name="m260" pointer-events="all"><title>FeurKing (feur25)
docs(getting-started): rewrite chart-methods EN+FR with hero/cards design
May 1, 2026 · +774/-1133</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="261" cx="935.04" cy="938.41" r="8.39" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.69" opacity="0.9500" data-sp-name="m261" pointer-events="all"><title>FeurKing (feur25)
feat: buuble plot variant &amp; docs updated
April 30, 2026 · +1526/-378</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="262" cx="876.89" cy="886.40" r="8.34" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.67" opacity="0.9500" data-sp-name="m262" pointer-events="all"><title>FeurKing (feur25)
feat: variant pie chart &amp; rewrok docs
May 1, 2026 · +1562/-270</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="263" cx="859.62" cy="919.83" r="8.31" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.66" opacity="0.9500" data-sp-name="m263" pointer-events="all"><title>FeurKing (feur25)
feat: violin details &amp; variant
May 2, 2026 · +1277/-512</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="264" cx="884.82" cy="960.59" r="8.16" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.61" opacity="0.9500" data-sp-name="m264" pointer-events="all"><title>FeurKing (feur25)
docs: restore 9-language examples in bar+line variants, fix API panel ID remapping and FR Signature extraction
April 27, 2026 · +1572/-5</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="265" cx="924.25" cy="882.57" r="8.09" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.59" opacity="0.9500" data-sp-name="m265" pointer-events="all"><title>FeurKing (feur25)
feat(heatmap): +3 variants density/contour/temporal + cumulative histogram clean step area (v2.4.11)
May 1, 2026 · +1474/-23</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="266" cx="923.62" cy="957.29" r="7.52" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.41" opacity="0.9500" data-sp-name="m266" pointer-events="all"><title>FeurKing (feur25)
docs(bar): redesign variant nav as left filing-cabinet tabs; fix per-variant preview links; reorder API blocks (signature/aliases/params/returns/multilang/preview) for FR &amp; EN
April 27, 2026 · +718/-129</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="267" cx="944.71" cy="917.21" r="7.36" fill="#ec4899" stroke="#ffffff" stroke-width="2.35" opacity="0.9500" data-sp-name="m267" pointer-events="all"><title>FeurKing (feur25)
fix(docs): remove blank lines inside code blocks (root cause of broken tab switching)
April 27, 2026 · +33/-669</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="268" cx="855.76" cy="901.71" r="7.34" fill="#ec4899" stroke="#ffffff" stroke-width="2.35" opacity="0.9500" data-sp-name="m268" pointer-events="all"><title>FeurKing (feur25)
docs: remove exemple section title
April 27, 2026 · +65/-618</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="269" cx="854.79" cy="937.70" r="7.32" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.34" opacity="0.9500" data-sp-name="m269" pointer-events="all"><title>FeurKing (feur25)
fix: regenerate bar variant previews with dark background - replace empty/transparent files
April 27, 2026 · +665/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="270" cx="888.64" cy="872.15" r="7.24" fill="#ec4899" stroke="#ffffff" stroke-width="2.32" opacity="0.9500" data-sp-name="m270" pointer-events="all"><title>FeurKing (feur25)
docs: code review for each langage
April 27, 2026 · +247/-358</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="271" cx="952.64" cy="932.75" r="7.21" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.31" opacity="0.9500" data-sp-name="m271" pointer-events="all"><title>FeurKing (feur25)
docs: boxplot - heatmap - pie md add fr description
May 2, 2026 · +354/-227</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="272" cx="940.98" cy="955.72" r="7.03" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.25" opacity="0.9500" data-sp-name="m272" pointer-events="all"><title>FeurKing (feur25)
docs: add dedicated preview files for relative, grouped-stacked, marimekko, pictogram, multicategory bar variants
April 27, 2026 · +441/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="273" cx="942.11" cy="884.57" r="6.99" fill="#ec4899" stroke="#ffffff" stroke-width="2.24" opacity="0.9500" data-sp-name="m273" pointer-events="all"><title>FeurKing (feur25)
feat(docs): variant pagination added &amp; descriptions removed in boxplot
May 2, 2026 · +132/-286</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="274" cx="858.82" cy="884.85" r="6.92" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.21" opacity="0.9500" data-sp-name="m274" pointer-events="all"><title>FeurKing (feur25)
docs: boxplot - heatmap - pie md add fr description
May 2, 2026 · +352/-17</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="275" cx="896.10" cy="974.55" r="6.91" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.21" opacity="0.9500" data-sp-name="m275" pointer-events="all"><title>FeurKing (feur25)
fix: regenerate 3 missing bar variant previews with correct dark background
April 27, 2026 · +239/-125</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="276" cx="867.23" cy="963.28" r="6.76" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.16" opacity="0.9500" data-sp-name="m276" pointer-events="all"><title>FeurKing (feur25)
docs(api-panel): vertical rail sidebar inside panel flex-row + iframe rescaling
April 27, 2026 · +178/-96</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="277" cx="915.62" cy="867.08" r="6.75" fill="#ec4899" stroke="#ffffff" stroke-width="2.16" opacity="0.9500" data-sp-name="m277" pointer-events="all"><title>FeurKing (feur25)
fix: variant nav redesign (underline tabs), fix FR sections encoding + pre/code
April 27, 2026 · +90/-182</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="278" cx="916.01" cy="972.64" r="6.74" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.16" opacity="0.9500" data-sp-name="m278" pointer-events="all"><title>FeurKing (feur25)
docs(chart-methods): add text_auto, text_position, text_angle, text_font, uniform_text, corner_radius_bars (Plotly-style features, v2.4.3)
April 27, 2026 · +263/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="279" cx="952.88" cy="902.34" r="6.73" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.15" opacity="0.9500" data-sp-name="m279" pointer-events="all"><title>FeurKing (feur25)
docs(api-panel): move variant switcher to top strip, strip iframes from Returns
April 27, 2026 · +132/-124</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="280" cx="843.15" cy="912.93" r="6.67" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.13" opacity="0.9500" data-sp-name="m280" pointer-events="all"><title>FeurKing (feur25)
docs: restructure bar variants below Returns, fix panel extraction, rm loading-lazy, full aliases
April 27, 2026 · +119/-107</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="281" cx="872.13" cy="869.16" r="6.66" fill="#ec4899" stroke="#ffffff" stroke-width="2.13" opacity="0.9500" data-sp-name="m281" pointer-events="all"><title>FeurKing (feur25)
docs: move bar code blocks to after Signature, fix panel extraction, restore loading-lazy
April 27, 2026 · +107/-115</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="282" cx="853.51" cy="954.50" r="6.65" fill="#ec4899" stroke="#ffffff" stroke-width="2.13" opacity="0.9500" data-sp-name="m282" pointer-events="all"><title>FeurKing (feur25)
docs: code review for each langage
April 27, 2026 · +107/-113</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="283" cx="900.72" cy="860.52" r="6.65" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.13" opacity="0.9500" data-sp-name="m283" pointer-events="all"><title>FeurKing (feur25)
docs(api-panel): ticket rail outside panel, pointing left + inline display fix
April 27, 2026 · +109/-107</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="284" cx="934.06" cy="970.75" r="6.63" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.12" opacity="0.9500" data-sp-name="m284" pointer-events="all"><title>FeurKing (feur25)
docs(api-panel): filing-cabinet ticket rail with relief + fix variant/code visibility
April 27, 2026 · +156/-54</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="285" cx="961.47" cy="918.61" r="6.58" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.11" opacity="0.9500" data-sp-name="m285" pointer-events="all"><title>FeurKing (feur25)
docs: eye icon everywhere + play buttons on all code tabs
April 28, 2026 · +173/-12</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="286" cx="840.55" cy="928.84" r="6.57" fill="#ec4899" stroke="#ffffff" stroke-width="2.10" opacity="0.9500" data-sp-name="m286" pointer-events="all"><title>FeurKing (feur25)
fix(docs): inline iframe height 380px in all 33 md files, rewrite tab sync with event delegation
April 27, 2026 · +89/-92</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="287" cx="880.02" cy="977.52" r="6.56" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.10" opacity="0.9500" data-sp-name="m287" pointer-events="all"><title>FeurKing (feur25)
feat(2.4.3): Plotly-style text_auto/text_position/text_angle/text_font/uniform_text/corner_radius_bars on all charts
April 27, 2026 · +172/-3</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="288" cx="935.81" cy="869.44" r="6.52" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.09" opacity="0.9500" data-sp-name="m288" pointer-events="all"><title>FeurKing (feur25)
docs(api-panel): hoist classeur rail as sticky bookmark sidebar glued to panel left edge
April 27, 2026 · +155/-4</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="289" cx="955.92" cy="949.00" r="6.48" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.07" opacity="0.9500" data-sp-name="m289" pointer-events="all"><title>FeurKing (feur25)
feat: warning badge in docs book + work in progress title
April 28, 2026 · +141/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="290" cx="843.54" cy="890.37" r="6.45" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.06" opacity="0.9500" data-sp-name="m290" pointer-events="all"><title>FeurKing (feur25)
style: merge chart-oject to chart-methods.md
April 27, 2026 · +124/-8</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="291" cx="882.30" cy="856.86" r="6.42" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.06" opacity="0.9500" data-sp-name="m291" pointer-events="all"><title>FeurKing (feur25)
histogram overlay: support N series via color_groups+palette, bigger preview (1100x520, 3 series); fix py_args_to_json int-list precedence; bump 2.4.7
May 1, 2026 · +69/-52</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="292" cx="840.27" cy="945.68" r="6.37" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.04" opacity="0.9500" data-sp-name="m292" pointer-events="all"><title>FeurKing (feur25)
fix(api-panel): rail in body stacking context (z-index:799) + positionRail tracking
April 28, 2026 · +65/-37</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="293" cx="958.13" cy="887.25" r="6.37" fill="#ec4899" stroke="#ffffff" stroke-width="2.04" opacity="0.9500" data-sp-name="m293" pointer-events="all"><title>FeurKing (feur25)
refractor: remove v2 directory for building project
April 28, 2026 · +0/-102</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="294" cx="907.40" cy="986.10" r="6.37" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.04" opacity="0.9500" data-sp-name="m294" pointer-events="all"><title>FeurKing (feur25)
feat(2.4.3): Plotly-style text_auto/text_position/text_angle/text_font/uniform_text/corner_radius_bars on all charts; chained methods + global config; docs updated
April 27, 2026 · +101/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="295" cx="856.23" cy="868.90" r="6.36" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.04" opacity="0.9500" data-sp-name="m295" pointer-events="all"><title>FeurKing (feur25)
feat(docs): styled method cards, sidebar improvements, fix panel collapse restores page width
April 27, 2026 · +99/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="296" cx="927.30" cy="856.20" r="6.33" fill="#ec4899" stroke="#ffffff" stroke-width="2.03" opacity="0.9500" data-sp-name="m296" pointer-events="all"><title>FeurKing (feur25)
fix(docs): style chart-methods refractor
April 27, 2026 · +28/-62</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="297" cx="864.35" cy="978.95" r="6.30" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.02" opacity="0.9500" data-sp-name="m297" pointer-events="all"><title>FeurKing (feur25)
feat(panel): add code tabs + auto-scaled iframe preview in API panel with lang sync
April 27, 2026 · +80/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="298" cx="968.99" cy="932.41" r="6.25" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.00" opacity="0.9500" data-sp-name="m298" pointer-events="all"><title>FeurKing (feur25)
fix(js): look for &lt;p&gt; siblings in &lt;pre&gt;, not inside &lt;code&gt; — correct DOM level
April 27, 2026 · +50/-17</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="299" cx="968.58" cy="904.60" r="6.25" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.00" opacity="0.9500" data-sp-name="m299" pointer-events="all"><title>FeurKing (feur25)
histogram: add native gap+orientation params (works on any variant); palette[0] color fallback; stronger gridlines (#cbd5e1 0.8 65%); docs updated; bump 2.4.8
May 1, 2026 · +43/-23</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="300" cx="949.74" cy="969.28" r="6.24" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.00" opacity="0.9500" data-sp-name="m300" pointer-events="all"><title>FeurKing (feur25)
feat(docs): redesign Code/Algo tabs — right-aligned pill, icons, dark/indigo theme
April 27, 2026 · +40/-23</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="301" cx="926.47" cy="984.55" r="6.24" fill="#ec4899" stroke="#ffffff" stroke-width="2.00" opacity="0.9500" data-sp-name="m301" pointer-events="all"><title>FeurKing (feur25)
refractor: css &amp; js to last commit - remove new ticket design
April 27, 2026 · +23/-40</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="302" cx="951.30" cy="871.37" r="6.21" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.99" opacity="0.9500" data-sp-name="m302" pointer-events="all"><title>FeurKing (feur25)
docs(bar): true protruding bookmark tabs + fix variant/multilang switching inside API panel
April 27, 2026 · +39/-17</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="303" cx="851.76" cy="970.13" r="6.20" fill="#ec4899" stroke="#ffffff" stroke-width="1.98" opacity="0.9500" data-sp-name="m303" pointer-events="all"><title>FeurKing (feur25)
fix(docs): switch langague translate en to fr warning pop up
April 28, 2026 · +7/-45</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="304" cx="890.18" cy="989.39" r="6.19" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.98" opacity="0.9500" data-sp-name="m304" pointer-events="all"><title>FeurKing (feur25)
fix(panel): hide tabs+iframe from main content, scale preview iframe with transform
April 27, 2026 · +35/-15</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="305" cx="912.94" cy="850.65" r="6.18" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.98" opacity="0.9500" data-sp-name="m305" pointer-events="all"><title>FeurKing (feur25)
fix(docs): reduce iframe height to 400px, sync code tab on language switch
April 27, 2026 · +48/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="306" cx="832.61" cy="901.32" r="6.13" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.96" opacity="0.9500" data-sp-name="m306" pointer-events="all"><title>FeurKing (feur25)
fix(api-panel): anchor rail with left+translateX(-100%) — eliminates viewport/scrollbar gap
April 28, 2026 · +20/-18</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="307" cx="828.64" cy="918.83" r="6.11" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.96" opacity="0.9500" data-sp-name="m307" pointer-events="all"><title>FeurKing (feur25)
fix(docs): switch langague translate en to fr warning pop up
April 28, 2026 · +27/-7</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="308" cx="867.13" cy="854.37" r="6.07" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.94" opacity="0.9500" data-sp-name="m308" pointer-events="all"><title>FeurKing (feur25)
fix(api-panel): code tab clicks broken by mdBook HTML-encoding of quotes
April 27, 2026 · +26/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="309" cx="893.72" cy="846.58" r="6.07" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.94" opacity="0.9500" data-sp-name="m309" pointer-events="all"><title>FeurKing (feur25)
docs: dynamic variant iframe for bar, fix FR section parity, fix bar aliases
April 27, 2026 · +14/-12</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="310" cx="842.24" cy="875.05" r="6.04" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.93" opacity="0.9500" data-sp-name="m310" pointer-events="all"><title>FeurKing (feur25)
fix: color pagination arrow header
May 2, 2026 · +11/-11</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="311" cx="839.33" cy="960.92" r="6.02" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.93" opacity="0.9500" data-sp-name="m311" pointer-events="all"><title>FeurKing (feur25)
fix(docs): js display different code cell
April 28, 2026 · +13/-6</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="312" cx="827.56" cy="937.23" r="6.02" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.93" opacity="0.9500" data-sp-name="m312" pointer-events="all"><title>FeurKing (feur25)
fix(panel): hide both lang iframes, fix preview height via absolute positioning
April 27, 2026 · +11/-7</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="313" cx="971.20" cy="947.38" r="6.00" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.92" opacity="0.9500" data-sp-name="m313" pointer-events="all"><title>FeurKing (feur25)
fix(api-panel): use clientWidth/clientHeight for rail position (fixes scrollbar gap on Windows)
April 28, 2026 · +11/-5</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="314" cx="963.24" cy="962.49" r="5.99" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.92" opacity="0.9500" data-sp-name="m314" pointer-events="all"><title>FeurKing (feur25)
fix(docs): correct PiP drag — use left coord not right, fix touch offset
April 27, 2026 · +9/-6</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="315" cx="976.90" cy="919.52" r="5.99" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.92" opacity="0.9500" data-sp-name="m315" pointer-events="all"><title>FeurKing (feur25)
fix(docs): robust iframe height selector + fix spTab wrap on SPA nav
April 27, 2026 · +10/-5</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="316" cx="943.50" cy="983.05" r="5.99" fill="#ec4899" stroke="#ffffff" stroke-width="1.92" opacity="0.9500" data-sp-name="m316" pointer-events="all"><title>FeurKing (feur25)
docs: 3 canges lade css &amp; js theme
April 28, 2026 · +7/-8</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="317" cx="873.13" cy="991.29" r="5.96" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.91" opacity="0.9500" data-sp-name="m317" pointer-events="all"><title>FeurKing (feur25)
fix(params-panel): stop extraction at sp-tabs/iframe boundary — root cause of tabs in API panel
April 27, 2026 · +11/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="318" cx="942.46" cy="855.59" r="5.96" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.91" opacity="0.9500" data-sp-name="m318" pointer-events="all"><title>FeurKing (feur25)
fix(api-panel): restore rail background (was transparent after refactor)
April 28, 2026 · +7/-4</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="319" cx="973.03" cy="890.20" r="5.94" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.90" opacity="0.9500" data-sp-name="m319" pointer-events="all"><title>FeurKing (feur25)
style: line-height set to 0 for chapter - sidebar
April 27, 2026 · +6/-3</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="320" cx="917.99" cy="996.99" r="5.94" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.90" opacity="0.9500" data-sp-name="m320" pointer-events="all"><title>FeurKing (feur25)
fix(api-panel): scroll + black bg corner under navbar
April 27, 2026 · +9/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="321" cx="828.67" cy="886.91" r="5.93" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.90" opacity="0.9500" data-sp-name="m321" pointer-events="all"><title>FeurKing (feur25)
docs: ramke pictogram &amp; marimekko plot rendering
May 1, 2026 · +4/-4</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="322" cx="966.02" cy="874.30" r="5.92" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.89" opacity="0.9500" data-sp-name="m322" pointer-events="all"><title>FeurKing (feur25)
fix(panel): increase iframe height + scrolling=no to eliminate residual scrollbar
April 27, 2026 · +4/-3</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="323" cx="900.94" cy="999.82" r="5.92" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.89" opacity="0.9500" data-sp-name="m323" pointer-events="all"><title>FeurKing (feur25)
fix(api-panel): clip panel shadow from bleeding over rail (inset clip-path)
April 28, 2026 · +4/-3</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="324" cx="826.92" cy="952.84" r="5.91" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.89" opacity="0.9500" data-sp-name="m324" pointer-events="all"><title>FeurKing (feur25)
fix(panel): remove loading=lazy on panel iframe to avoid height !important conflict
April 27, 2026 · +4/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="325" cx="876.47" cy="842.81" r="5.91" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.89" opacity="0.9500" data-sp-name="m325" pointer-events="all"><title>FeurKing (feur25)
fix: give panel preview iframe an id so spVar can update its src on variant switch
April 27, 2026 · +5/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="326" cx="852.27" cy="854.28" r="5.91" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.89" opacity="0.9500" data-sp-name="m326" pointer-events="all"><title>FeurKing (feur25)
fix: regenerate relative/grouped-stacked/marimekko bar previews with non-zero bars
April 27, 2026 · +3/-3</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="327" cx="924.65" cy="841.31" r="5.91" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.89" opacity="0.9500" data-sp-name="m327" pointer-events="all"><title>FeurKing (feur25)
fix(api-panel): panel renders on top of ticket rail (z-index)
April 28, 2026 · +5/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="328" cx="850.58" cy="985.04" r="5.88" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.88" opacity="0.9500" data-sp-name="m328" pointer-events="all"><title>FeurKing (feur25)
style: chapter sidebar margin reset
April 27, 2026 · +2/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="329" cx="905.56" cy="837.67" r="5.86" fill="#ec4899" stroke="#ffffff" stroke-width="1.88" opacity="0.9500" data-sp-name="m329" pointer-events="all"><title>FeurKing (feur25)
docs: rename index file to api md file
April 27, 2026 · +1/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="330" cx="819.09" cy="907.47" r="5.85" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.87" opacity="0.9500" data-sp-name="m330" pointer-events="all"><title>FeurKing (feur25)
chore: bump v2/src submodule pointer (2.4.3 features + docs)
April 27, 2026 · +1/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="331" cx="983.45" cy="906.34" r="5.85" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.87" opacity="0.9500" data-sp-name="m331" pointer-events="all"><title>FeurKing (feur25)
chore: bump v2/src submodule (bar docs filing-cabinet redesign)
April 27, 2026 · +1/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="332" cx="936.27" cy="995.87" r="5.85" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.87" opacity="0.9500" data-sp-name="m332" pointer-events="all"><title>FeurKing (feur25)
docs: bump submodule for protruding bookmark tabs + variant switch fix
April 27, 2026 · +1/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="333" cx="837.87" cy="975.59" r="5.85" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.87" opacity="0.9500" data-sp-name="m333" pointer-events="all"><title>FeurKing (feur25)
docs: bump submodule for sticky bookmark sidebar on API panel
April 27, 2026 · +1/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="334" cx="957.01" cy="857.57" r="5.85" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.87" opacity="0.9500" data-sp-name="m334" pointer-events="all"><title>FeurKing (feur25)
docs: bump submodule - variant strip at top + iframe fix
April 27, 2026 · +1/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="335" cx="982.77" cy="938.28" r="5.85" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.87" opacity="0.9500" data-sp-name="m335" pointer-events="all"><title>FeurKing (feur25)
docs: bump submodule - vertical rail sidebar + iframe rescaling
April 27, 2026 · +1/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="336" cx="962.45" cy="977.19" r="5.85" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.87" opacity="0.9500" data-sp-name="m336" pointer-events="all"><title>FeurKing (feur25)
docs: bump submodule - filing cabinet rail + code fix
April 27, 2026 · +1/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="337" cx="882.79" cy="1002.35" r="5.85" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.87" opacity="0.9500" data-sp-name="m337" pointer-events="all"><title>FeurKing (feur25)
docs: bump submodule - outside rail + code fix
April 27, 2026 · +1/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="338" cx="816.55" cy="927.43" r="5.85" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.87" opacity="0.9500" data-sp-name="m338" pointer-events="all"><title>FeurKing (feur25)
docs: bump submodule - scroll + black bg fix
April 27, 2026 · +1/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="339" cx="839.08" cy="860.63" r="5.85" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.87" opacity="0.9500" data-sp-name="m339" pointer-events="all"><title>FeurKing (feur25)
docs: bump submodule - code tab fix
April 27, 2026 · +1/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="340" cx="859.45" cy="996.64" r="5.85" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.87" opacity="0.9500" data-sp-name="m340" pointer-events="all"><title>FeurKing (feur25)
docs: bump submodule - z-index fix
April 28, 2026 · +1/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="341" cx="977.81" cy="960.52" r="5.82" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.86" opacity="0.9500" data-sp-name="m341" pointer-events="all"><title>FeurKing (feur25)
docs: update bar variant previews
April 27, 2026 · +1/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="342" cx="827.75" cy="872.31" r="5.82" fill="#ec4899" stroke="#ffffff" stroke-width="1.86" opacity="0.9500" data-sp-name="m342" pointer-events="all"><title>FeurKing (feur25)
fix(api-panel): scroll + black bg (rebased)
April 27, 2026 · +0/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="343" cx="558.87" cy="919.90" r="14.37" fill="#ec4899" stroke="#ffffff" stroke-width="4.60" opacity="0.9500" data-sp-name="m343" pointer-events="all"><title>FeurKing (feur25)
feat: lollipop &amp; parallel coordinates charts variant
May 6, 2026 · +4361/-16018</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="344" cx="590.04" cy="919.90" r="13.93" fill="#2dd4bf" stroke="#ffffff" stroke-width="4.46" opacity="0.9500" data-sp-name="m344" pointer-events="all"><title>FeurKing (feur25)
feat: variant waterfall - sunburst - treemap - candlestick charts
May 5, 2026 · +16252/-2077</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="345" cx="574.88" cy="945.62" r="13.04" fill="#ec4899" stroke="#ffffff" stroke-width="4.17" opacity="0.9500" data-sp-name="m345" pointer-events="all"><title>FeurKing (feur25)
fix: gauge bar elemts
May 6, 2026 · +269/-14315</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="346" cx="574.88" cy="894.56" r="12.73" fill="#2dd4bf" stroke="#ffffff" stroke-width="4.07" opacity="0.9500" data-sp-name="m346" pointer-events="all"><title>FeurKing (feur25)
feat: variant kde - ridgeline - radar charts
May 5, 2026 · +12316/-1027</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="347" cx="546.39" cy="947.03" r="12.60" fill="#2dd4bf" stroke="#ffffff" stroke-width="4.03" opacity="0.9500" data-sp-name="m347" pointer-events="all"><title>FeurKing (feur25)
feat: variant dumbbel - bullet - gauge charts
May 5, 2026 · +11551/-1314</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="348" cx="530.66" cy="925.18" r="11.44" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.66" opacity="0.9500" data-sp-name="m348" pointer-events="all"><title>FeurKing (feur25)
feat: variant slope &amp; funnel charts
May 5, 2026 · +8144/-714</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="349" cx="549.51" cy="894.56" r="9.76" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.12" opacity="0.9500" data-sp-name="m349" pointer-events="all"><title>FeurKing (feur25)
feat: word cloud familly variant
May 6, 2026 · +4017/-381</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="350" cx="529.35" cy="902.04" r="8.86" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.83" opacity="0.9500" data-sp-name="m350" pointer-events="all"><title>FeurKing (feur25)
fix: ml methods increase speedup
May 5, 2026 · +1834/-805</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="351" cx="559.53" cy="875.81" r="8.62" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.76" opacity="0.9500" data-sp-name="m351" pointer-events="all"><title>FeurKing (feur25)
docs: variant deluxe/premium preview html rendering
May 8, 2026 · +2246/-4</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="352" cx="522.35" cy="946.50" r="8.56" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.74" opacity="0.9500" data-sp-name="m352" pointer-events="all"><title>FeurKing (feur25)
fix: world cloud variant refractored
May 6, 2026 · +1620/-542</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="353" cx="561.21" cy="965.51" r="8.21" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.63" opacity="0.9500" data-sp-name="m353" pointer-events="all"><title>FeurKing (feur25)
feat; add some other variant &amp; repair bar chart deluxe
May 8, 2026 · +1609/-36</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="354" cx="532.61" cy="882.38" r="8.19" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.62" opacity="0.9500" data-sp-name="m354" pointer-events="all"><title>FeurKing (feur25)
docs: variant deluxe/premium preview html rendering
May 8, 2026 · +1523/-105</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="355" cx="598.61" cy="896.42" r="8.19" fill="#ec4899" stroke="#ffffff" stroke-width="2.62" opacity="0.9500" data-sp-name="m355" pointer-events="all"><title>FeurKing (feur25)
docs: index.md ml documentation re make
May 5, 2026 · +556/-1068</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="356" cx="598.68" cy="943.16" r="8.00" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.56" opacity="0.9500" data-sp-name="m356" pointer-events="all"><title>FeurKing (feur25)
feat: rewritten fit method; RidgeClassifier - LogisticRegression / LinearSVC / LinearSVR &amp; TruncatedSVD
May 4, 2026 · +1137/-237</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="357" cx="512.54" cy="912.26" r="7.94" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.54" opacity="0.9500" data-sp-name="m357" pointer-events="all"><title>FeurKing (feur25)
feat: themes custom for all plot
May 9, 2026 · +1275/-28</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="358" cx="509.66" cy="932.05" r="7.78" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.49" opacity="0.9500" data-sp-name="m358" pointer-events="all"><title>FeurKing (feur25)
docs: css design system ml block updated
May 4, 2026 · +1038/-87</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="359" cx="578.22" cy="871.51" r="7.68" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.46" opacity="0.9500" data-sp-name="m359" pointer-events="all"><title>FeurKing (feur25)
fix: world cloud variant remake it
May 6, 2026 · +739/-273</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="360" cx="530.46" cy="963.74" r="7.61" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.44" opacity="0.9500" data-sp-name="m360" pointer-events="all"><title>FeurKing (feur25)
feat: variant galaxy - plasma
May 8, 2026 · +583/-358</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="361" cx="579.62" cy="968.65" r="7.58" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.43" opacity="0.9500" data-sp-name="m361" pointer-events="all"><title>FeurKing (feur25)
docs: variant deluxe/premium added
May 8, 2026 · +914/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="362" cx="515.18" cy="888.94" r="7.56" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.42" opacity="0.9500" data-sp-name="m362" pointer-events="all"><title>FeurKing (feur25)
feat: features added - export powerbi; table - gpu backend &amp; cloud system
May 4, 2026 · +887/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="363" cx="611.73" cy="909.31" r="7.32" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.34" opacity="0.9500" data-sp-name="m363" pointer-events="all"><title>FeurKing (feur25)
feat: add word cloud variants
May 6, 2026 · +626/-46</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="364" cx="611.60" cy="930.50" r="7.21" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.31" opacity="0.9500" data-sp-name="m364" pointer-events="all"><title>FeurKing (feur25)
docs: redesign telemetry page with FR/EN, styled code cells, custom CSS
May 7, 2026 · +451/-130</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="365" cx="594.48" cy="878.63" r="7.19" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.30" opacity="0.9500" data-sp-name="m365" pointer-events="all"><title>FeurKing (feur25)
docs(ml): index.md updated — accurate in EN and FR
May 5, 2026 · +303/-259</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="366" cx="595.42" cy="960.88" r="7.14" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.29" opacity="0.9500" data-sp-name="m366" pointer-events="all"><title>FeurKing (feur25)
feat: telemetry explained
May 7, 2026 · +462/-63</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="367" cx="542.92" cy="867.38" r="7.12" fill="#ec4899" stroke="#ffffff" stroke-width="2.28" opacity="0.9500" data-sp-name="m367" pointer-events="all"><title>FeurKing (feur25)
docs(ml): index.md clear all content
May 5, 2026 · +0/-510</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="368" cx="544.98" cy="973.47" r="6.99" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.24" opacity="0.9500" data-sp-name="m368" pointer-events="all"><title>FeurKing (feur25)
feat: telemtry user consent - github action workflow
May 6, 2026 · +406/-10</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="369" cx="500.83" cy="898.84" r="6.99" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.24" opacity="0.9500" data-sp-name="m369" pointer-events="all"><title>FeurKing (feur25)
feat: telemetry code cell updated
May 7, 2026 · +294/-122</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="370" cx="566.35" cy="858.77" r="6.86" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.19" opacity="0.9500" data-sp-name="m370" pointer-events="all"><title>FeurKing (feur25)
fix: convert ## H2 to html h2 in lang-fr, add Code labels in sp-variant sections
May 6, 2026 · +181/-149</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="371" cx="504.23" cy="948.65" r="6.80" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.18" opacity="0.9500" data-sp-name="m371" pointer-events="all"><title>FeurKing (feur25)
feat: telemtry &amp; github token added
May 7, 2026 · +255/-44</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="372" cx="497.04" cy="920.25" r="6.62" fill="#ec4899" stroke="#ffffff" stroke-width="2.12" opacity="0.9500" data-sp-name="m372" pointer-events="all"><title>FeurKing (feur25)
fix: remove stray &lt;/div&gt; before sp-preview-label in 12 md files
May 6, 2026 · +0/-201</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="373" cx="513.45" cy="962.18" r="6.59" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.11" opacity="0.9500" data-sp-name="m373" pointer-events="all"><title>FeurKing (feur25)
feat: Massive improvements metrics methods
May 4, 2026 · +156/-34</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="374" cx="568.53" cy="981.54" r="6.54" fill="#ec4899" stroke="#ffffff" stroke-width="2.09" opacity="0.9500" data-sp-name="m374" pointer-events="all"><title>FeurKing (feur25)
v2.7.1: redesign telemetry.md with enhanced visual styling, animations, and remove all code comments
May 7, 2026 · +78/-90</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="375" cx="518.35" cy="872.58" r="6.23" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.00" opacity="0.9500" data-sp-name="m375" pointer-events="all"><title>FeurKing (feur25)
fix: speed algo fit upgraded
May 4, 2026 · +36/-26</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="376" cx="615.35" cy="946.23" r="6.08" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.95" opacity="0.9500" data-sp-name="m376" pointer-events="all"><title>FeurKing (feur25)
feat: gpu feat cuda toolkit
May 4, 2026 · +26/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="377" cx="615.46" cy="893.51" r="6.03" fill="#ec4899" stroke="#ffffff" stroke-width="1.93" opacity="0.9500" data-sp-name="m377" pointer-events="all"><title>FeurKing (feur25)
docs: introduction fr remove free text
May 4, 2026 · +9/-11</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="378" cx="623.69" cy="920.06" r="5.88" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.88" opacity="0.9500" data-sp-name="m378" pointer-events="all"><title>FeurKing (feur25)
fix: docs path in workflow
May 7, 2026 · +2/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="379" cx="610.37" cy="879.66" r="5.85" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.87" opacity="0.9500" data-sp-name="m379" pointer-events="all"><title>FeurKing (feur25)
fix: params-panel.js recognise unaccented &#x27;Parametres&#x27; in FR h2 lookup
May 6, 2026 · +1/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="380" cx="219.82" cy="920.93" r="10.45" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.34" opacity="0.9500" data-sp-name="m380" pointer-events="all"><title>FeurKing (feur25)
fix(wasm): rebuild as no-modules target, restore window.SeraplotWASM wrapper
May 15, 2026 · +3106/-2946</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="381" cx="243.35" cy="920.93" r="10.20" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.26" opacity="0.9500" data-sp-name="m381" pointer-events="all"><title>FeurKing (feur25)
feat(charts): add demo() per family + wire playground to canonical WASM examples
May 15, 2026 · +3294/-2126</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="382" cx="231.83" cy="940.32" r="9.47" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.03" opacity="0.9500" data-sp-name="m382" pointer-events="all"><title>FeurKing (feur25)
feat(playground): self-maintaining via unified WASM dispatch + wow editor redesign
May 15, 2026 · +2226/-1563</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="383" cx="231.82" cy="902.44" r="8.72" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.79" opacity="0.9500" data-sp-name="m383" pointer-events="all"><title>FeurKing (feur25)
feat: playground 100% WASM, zero server
May 12, 2026 · +1964/-439</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="384" cx="211.72" cy="940.40" r="7.75" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.48" opacity="0.9500" data-sp-name="m384" pointer-events="all"><title>FeurKing (feur25)
feat(docs): playground, cell stream plot
May 11, 2026 · +945/-146</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="385" cx="212.75" cy="901.33" r="7.50" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.40" opacity="0.9500" data-sp-name="m385" pointer-events="all"><title>FeurKing (feur25)
feat: playground server - github workflow
May 11, 2026 · +517/-315</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="386" cx="199.84" cy="926.74" r="7.47" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.39" opacity="0.9500" data-sp-name="m386" pointer-events="all"><title>FeurKing (feur25)
refactor(plot): distribute DEMO_KWARGS const into each variant file + family-level demo_kwargs() dispatcher
May 16, 2026 · +706/-99</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="387" cx="196.74" cy="909.20" r="7.46" fill="#ec4899" stroke="#ffffff" stroke-width="2.39" opacity="0.9500" data-sp-name="m387" pointer-events="all"><title>FeurKing (feur25)
feat(playground): live websocket playground (no hardcoded variants)
May 15, 2026 · +244/-553</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="388" cx="194.11" cy="943.36" r="7.23" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.31" opacity="0.9500" data-sp-name="m388" pointer-events="all"><title>FeurKing (feur25)
feat(playground): Monaco editor + variant param hints + theme/multi-call support
May 15, 2026 · +341/-249</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="389" cx="222.02" cy="886.44" r="7.16" fill="#ec4899" stroke="#ffffff" stroke-width="2.29" opacity="0.9500" data-sp-name="m389" pointer-events="all"><title>FeurKing (feur25)
feat: playground variant tabs per doc page, remove dropdown
May 13, 2026 · +248/-294</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="390" cx="220.27" cy="955.67" r="6.86" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.20" opacity="0.9500" data-sp-name="m390" pointer-events="all"><title>FeurKing (feur25)
feat(playground): in-browser WASM live preview with per-chart variants
May 15, 2026 · +243/-90</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="391" cx="250.13" cy="902.33" r="6.72" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.15" opacity="0.9500" data-sp-name="m391" pointer-events="all"><title>FeurKing (feur25)
feat(playground): auto-discover variants from doc DOM signatures
May 15, 2026 · +189/-62</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="392" cx="184.34" cy="920.43" r="6.39" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.04" opacity="0.9500" data-sp-name="m392" pointer-events="all"><title>FeurKing (feur25)
fix(playground): correct demo field names + per-variant data dispatch for all chart families
May 15, 2026 · +73/-35</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="393" cx="198.50" cy="892.64" r="6.32" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.02" opacity="0.9500" data-sp-name="m393" pointer-events="all"><title>FeurKing (feur25)
feat: instant chart display, dark iframe bg, resize divider, better UI
May 12, 2026 · +56/-29</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="394" cx="250.37" cy="938.94" r="6.24" fill="#ec4899" stroke="#ffffff" stroke-width="2.00" opacity="0.9500" data-sp-name="m394" pointer-events="all"><title>FeurKing (feur25)
chore: remove playground-server workflow (credits)
May 15, 2026 · +0/-64</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="395" cx="204.32" cy="956.10" r="6.22" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.99" opacity="0.9500" data-sp-name="m395" pointer-events="all"><title>FeurKing (feur25)
fix(playground): place under description, populate all known kwargs, diagnostic on empty render
May 15, 2026 · +40/-17</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="396" cx="238.17" cy="885.90" r="6.12" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.96" opacity="0.9500" data-sp-name="m396" pointer-events="all"><title>FeurKing (feur25)
fix: variant switching race condition, editor lineWrapping, fixed height layout
May 13, 2026 · +22/-13</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="397" cx="235.84" cy="958.28" r="6.05" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.94" opacity="0.9500" data-sp-name="m397" pointer-events="all"><title>FeurKing (feur25)
fix: playground url branch fallback master/main
May 11, 2026 · +15/-8</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="398" cx="260.92" cy="913.56" r="5.97" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.91" opacity="0.9500" data-sp-name="m398" pointer-events="all"><title>FeurKing (feur25)
fix: bar variant dispatch to correct WASM functions (grouped, stacked, horizontal)
May 14, 2026 · +11/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="399" cx="184.51" cy="898.43" r="5.95" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.90" opacity="0.9500" data-sp-name="m399" pointer-events="all"><title>FeurKing (feur25)
fix(playground): use aurora/frost theme for multi-series bar variants
May 15, 2026 · +5/-5</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="400" cx="261.03" cy="928.33" r="5.92" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.89" opacity="0.9500" data-sp-name="m400" pointer-events="all"><title>FeurKing (feur25)
fix: WASM copied to docs/theme output, remove allow-same-origin sandbox
May 12, 2026 · +4/-3</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="401" cx="180.42" cy="935.08" r="5.89" fill="#ec4899" stroke="#ffffff" stroke-width="1.89" opacity="0.9500" data-sp-name="m401" pointer-events="all"><title>FeurKing (feur25)
fix: use async WebAssembly.instantiate for 2.5MB WASM
May 12, 2026 · +2/-3</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="402" cx="207.29" cy="880.38" r="5.88" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.88" opacity="0.9500" data-sp-name="m402" pointer-events="all"><title>FeurKing (feur25)
fix: workflow git pull --rebase before push
May 12, 2026 · +2/-2</title></circle>
<polygon class="sp-anch" points="249.95,948.05 255.01,950.98 255.01,956.82 249.95,959.74 244.89,956.82 244.89,950.98" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.29" opacity="0.9500" data-sp-grp="github-actions[bot]" data-group="github-actions[bot]" data-idx="403" data-sp-name="m403" pointer-events="all"><title>github-actions[bot]
chore: playground url [skip ci]
May 11, 2026 · +1/-1</title></polygon>
<polygon class="sp-anch" points="174.39,903.21 179.45,906.14 179.45,911.98 174.39,914.90 169.32,911.98 169.32,906.14" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.29" opacity="0.9500" data-sp-grp="github-actions[bot]" data-group="github-actions[bot]" data-idx="404" data-sp-name="m404" pointer-events="all"><title>github-actions[bot]
chore: playground url [skip ci]
May 11, 2026 · +1/-1</title></polygon>
<polygon class="sp-anch" points="252.96,881.31 258.02,884.23 258.02,890.08 252.96,893.00 247.90,890.08 247.90,884.23" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.29" opacity="0.9500" data-sp-grp="github-actions[bot]" data-group="github-actions[bot]" data-idx="405" data-sp-name="m405" pointer-events="all"><title>github-actions[bot]
chore: playground offline [skip ci]
May 11, 2026 · +1/-1</title></polygon>
<polygon class="sp-anch" points="189.60,952.81 194.66,955.74 194.66,961.58 189.60,964.50 184.53,961.58 184.53,955.74" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.29" opacity="0.9500" data-sp-grp="github-actions[bot]" data-group="github-actions[bot]" data-idx="406" data-sp-name="m406" pointer-events="all"><title>github-actions[bot]
chore: playground url [skip ci]
May 11, 2026 · +1/-1</title></polygon>
<polygon class="sp-anch" points="212.02,963.05 217.09,965.97 217.09,971.82 212.02,974.74 206.96,971.82 206.96,965.97" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.29" opacity="0.9500" data-sp-grp="github-actions[bot]" data-group="github-actions[bot]" data-idx="407" data-sp-name="m407" pointer-events="all"><title>github-actions[bot]
chore: playground url [skip ci]
May 11, 2026 · +1/-1</title></polygon>
<polygon class="sp-anch" points="230.66,867.26 235.72,870.18 235.72,876.02 230.66,878.95 225.60,876.02 225.60,870.18" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.29" opacity="0.9500" data-sp-grp="github-actions[bot]" data-group="github-actions[bot]" data-idx="408" data-sp-name="m408" pointer-events="all"><title>github-actions[bot]
chore: playground url [skip ci]
May 12, 2026 · +1/-1</title></polygon>
<polygon class="sp-anch" points="226.68,964.03 231.74,966.95 231.74,972.80 226.68,975.72 221.62,972.80 221.62,966.95" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.29" opacity="0.9500" data-sp-grp="github-actions[bot]" data-group="github-actions[bot]" data-idx="409" data-sp-name="m409" pointer-events="all"><title>github-actions[bot]
chore: playground offline [skip ci]
May 12, 2026 · +1/-1</title></polygon>
<polygon class="sp-anch" points="264.92,936.60 269.99,939.52 269.99,945.37 264.92,948.29 259.86,945.37 259.86,939.52" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.29" opacity="0.9500" data-sp-grp="github-actions[bot]" data-group="github-actions[bot]" data-idx="410" data-sp-name="m410" pointer-events="all"><title>github-actions[bot]
chore: playground url [skip ci]
May 12, 2026 · +1/-1</title></polygon>
<polygon class="sp-anch" points="186.28,878.02 191.35,880.94 191.35,886.79 186.28,889.71 181.22,886.79 181.22,880.94" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.29" opacity="0.9500" data-sp-grp="github-actions[bot]" data-group="github-actions[bot]" data-idx="411" data-sp-name="m411" pointer-events="all"><title>github-actions[bot]
chore: playground url [skip ci]
May 12, 2026 · +1/-1</title></polygon>
<polygon class="sp-anch" points="169.91,919.07 174.97,922.00 174.97,927.84 169.91,930.76 164.85,927.84 164.85,922.00" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.29" opacity="0.9500" data-sp-grp="github-actions[bot]" data-group="github-actions[bot]" data-idx="412" data-sp-name="m412" pointer-events="all"><title>github-actions[bot]
chore: playground offline [skip ci]
May 12, 2026 · +1/-1</title></polygon>
<polygon class="sp-anch" points="265.32,893.69 270.38,896.62 270.38,902.46 265.32,905.38 260.26,902.46 260.26,896.62" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.29" opacity="0.9500" data-sp-grp="github-actions[bot]" data-group="github-actions[bot]" data-idx="413" data-sp-name="m413" pointer-events="all"><title>github-actions[bot]
chore: playground url [skip ci]
May 12, 2026 · +1/-1</title></polygon>
<polygon class="sp-anch" points="178.24,943.69 183.30,946.61 183.30,952.46 178.24,955.38 173.17,952.46 173.17,946.61" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.29" opacity="0.9500" data-sp-grp="github-actions[bot]" data-group="github-actions[bot]" data-idx="414" data-sp-name="m414" pointer-events="all"><title>github-actions[bot]
chore: playground offline [skip ci]
May 12, 2026 · +1/-1</title></polygon>
<polygon class="sp-anch" points="216.63,863.31 221.69,866.23 221.69,872.08 216.63,875.00 211.57,872.08 211.57,866.23" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.29" opacity="0.9500" data-sp-grp="github-actions[bot]" data-group="github-actions[bot]" data-idx="415" data-sp-name="m415" pointer-events="all"><title>github-actions[bot]
chore: playground url [skip ci]
May 13, 2026 · +1/-1</title></polygon>
<polygon class="sp-anch" points="273.65,915.04 278.71,917.97 278.71,923.81 273.65,926.74 268.59,923.81 268.59,917.97" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.29" opacity="0.9500" data-sp-grp="github-actions[bot]" data-group="github-actions[bot]" data-idx="416" data-sp-name="m416" pointer-events="all"><title>github-actions[bot]
chore: playground offline [skip ci]
May 13, 2026 · +1/-1</title></polygon>
<polygon class="sp-anch" points="246.91,868.06 251.97,870.98 251.97,876.82 246.91,879.75 241.85,876.82 241.85,870.98" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.29" opacity="0.9500" data-sp-grp="github-actions[bot]" data-group="github-actions[bot]" data-idx="417" data-sp-name="m417" pointer-events="all"><title>github-actions[bot]
chore: playground url [skip ci]
May 13, 2026 · +1/-1</title></polygon>
<polygon class="sp-anch" points="246.85,962.29 251.91,965.21 251.91,971.06 246.85,973.98 241.78,971.06 241.78,965.21" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.29" opacity="0.9500" data-sp-grp="github-actions[bot]" data-group="github-actions[bot]" data-idx="418" data-sp-name="m418" pointer-events="all"><title>github-actions[bot]
chore: playground url [skip ci]
May 13, 2026 · +1/-1</title></polygon>
<polygon class="sp-anch" points="195.13,866.44 200.20,869.37 200.20,875.21 195.13,878.13 190.07,875.21 190.07,869.37" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.29" opacity="0.9500" data-sp-grp="github-actions[bot]" data-group="github-actions[bot]" data-idx="419" data-sp-name="m419" pointer-events="all"><title>github-actions[bot]
chore: playground offline [skip ci]
May 13, 2026 · +1/-1</title></polygon>
<polygon class="sp-anch" points="197.58,965.00 202.65,967.92 202.65,973.77 197.58,976.69 192.52,973.77 192.52,967.92" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.29" opacity="0.9500" data-sp-grp="github-actions[bot]" data-group="github-actions[bot]" data-idx="420" data-sp-name="m420" pointer-events="all"><title>github-actions[bot]
chore: playground url [skip ci]
May 13, 2026 · +1/-1</title></polygon>
<polygon class="sp-anch" points="170.22,889.25 175.28,892.17 175.28,898.02 170.22,900.94 165.16,898.02 165.16,892.17" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.29" opacity="0.9500" data-sp-grp="github-actions[bot]" data-group="github-actions[bot]" data-idx="421" data-sp-name="m421" pointer-events="all"><title>github-actions[bot]
telemetry: append events [skip ci]
May 13, 2026 · +2/-0</title></polygon>
<polygon class="sp-anch" points="166.35,933.20 171.41,936.12 171.41,941.97 166.35,944.89 161.29,941.97 161.29,936.12" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.29" opacity="0.9500" data-sp-grp="github-actions[bot]" data-group="github-actions[bot]" data-idx="422" data-sp-name="m422" pointer-events="all"><title>github-actions[bot]
chore: playground url [skip ci]
May 14, 2026 · +1/-1</title></polygon>
<polygon class="sp-anch" points="264.19,951.15 269.25,954.07 269.25,959.92 264.19,962.84 259.12,959.92 259.12,954.07" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.29" opacity="0.9500" data-sp-grp="github-actions[bot]" data-group="github-actions[bot]" data-idx="423" data-sp-name="m423" pointer-events="all"><title>github-actions[bot]
chore: playground offline [skip ci]
May 14, 2026 · +1/-1</title></polygon>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="424" cx="212.29" cy="1259.26" r="8.87" fill="#ec4899" stroke="#ffffff" stroke-width="2.84" opacity="0.9500" data-sp-name="m424" pointer-events="all"><title>FeurKing (feur25)
feat: demon docs repair
May 21, 2026 · +499/-2167</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="425" cx="232.31" cy="1259.26" r="8.27" fill="#ec4899" stroke="#ffffff" stroke-width="2.65" opacity="0.9500" data-sp-name="m425" pointer-events="all"><title>FeurKing (feur25)
fix(docs) : clear all code cell foreach md in 2d directory
May 21, 2026 · +443/-1286</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="426" cx="222.87" cy="1275.12" r="7.31" fill="#ec4899" stroke="#ffffff" stroke-width="2.34" opacity="0.9500" data-sp-name="m426" pointer-events="all"><title>FeurKing (feur25)
macro-based chart params registry, delete demos.rs
May 24, 2026 · +218/-444</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="427" cx="222.86" cy="1243.76" r="7.01" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.24" opacity="0.9500" data-sp-name="m427" pointer-events="all"><title>FeurKing (feur25)
feat: Create SeraML independant to SeraPlot
May 24, 2026 · +405/-26</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="428" cx="206.08" cy="1276.60" r="6.66" fill="#ec4899" stroke="#ffffff" stroke-width="2.13" opacity="0.9500" data-sp-name="m428" pointer-events="all"><title>FeurKing (feur25)
decorator-based chart params: remove for_each_chart_params!, restore build.rs auto-scan
May 24, 2026 · +2/-220</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="429" cx="563.31" cy="1260.03" r="12.82" fill="#ec4899" stroke="#ffffff" stroke-width="4.10" opacity="0.9500" data-sp-name="m429" pointer-events="all"><title>FeurKing (feur25)
feat: rework framework doc generated - added decorator
May 29, 2026 · +6315/-7379</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="430" cx="589.84" cy="1260.03" r="10.83" fill="#ec4899" stroke="#ffffff" stroke-width="3.47" opacity="0.9500" data-sp-name="m430" pointer-events="all"><title>FeurKing (feur25)
feat: rework builder Sera Framework
May 30, 2026 · +3485/-3588</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="431" cx="578.38" cy="1280.22" r="9.50" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.04" opacity="0.9500" data-sp-name="m431" pointer-events="all"><title>FeurKing (feur25)
feat: cross_bindings between all langage used in Sera
May 30, 2026 · +3402/-436</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="432" cx="578.35" cy="1240.35" r="9.07" fill="#ec4899" stroke="#ffffff" stroke-width="2.90" opacity="0.9500" data-sp-name="m432" pointer-events="all"><title>FeurKing (feur25)
archive: backup snapshot 27-05 before framework cleaned
May 27, 2026 · +2/-3011</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="433" cx="557.28" cy="1284.06" r="9.07" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.90" opacity="0.9500" data-sp-name="m433" pointer-events="all"><title>FeurKing (feur25)
fix(vscode): fix WASM infinite loading - CSP connect-src + Monaco worker
May 25, 2026 · +3010/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="434" cx="557.94" cy="1236.00" r="8.92" fill="#ec4899" stroke="#ffffff" stroke-width="2.85" opacity="0.9500" data-sp-name="m434" pointer-events="all"><title>FeurKing (feur25)
feat: rework Sera Framework &amp; updated doc get params
May 28, 2026 · +1003/-1740</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="435" cx="541.60" cy="1248.60" r="8.84" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.83" opacity="0.9500" data-sp-name="m435" pointer-events="all"><title>FeurKing (feur25)
fix(wasm): regenerate seraplot-web.js with correct seraplot_bg.js namespace
May 25, 2026 · +1660/-940</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="436" cx="541.63" cy="1270.85" r="8.53" fill="#ec4899" stroke="#ffffff" stroke-width="2.73" opacity="0.9500" data-sp-name="m436" pointer-events="all"><title>FeurKing (feur25)
feat: rework Sera Framework &amp; updated doc get params
May 28, 2026 · +1034/-1073</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="437" cx="525.73" cy="1260.02" r="7.83" fill="#ec4899" stroke="#ffffff" stroke-width="2.51" opacity="0.9500" data-sp-name="m437" pointer-events="all"><title>FeurKing (feur25)
feat: functions auto-mapped js extract pattern with macro
May 28, 2026 · +559/-617</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="438" cx="538.67" cy="1289.47" r="7.44" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.38" opacity="0.9500" data-sp-name="m438" pointer-events="all"><title>FeurKing (feur25)
fix(line): map x_labels to labels in build_line for single-series renderers
May 25, 2026 · +682/-92</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="439" cx="540.12" cy="1229.91" r="7.04" fill="#ec4899" stroke="#ffffff" stroke-width="2.25" opacity="0.9500" data-sp-name="m439" pointer-events="all"><title>FeurKing (feur25)
refactor(bindings): split python bridges and unify native adapters
May 30, 2026 · +210/-238</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="440" cx="571.29" cy="1222.75" r="7.02" fill="#ec4899" stroke="#ffffff" stroke-width="2.24" opacity="0.9500" data-sp-name="m440" pointer-events="all"><title>FeurKing (feur25)
feat(playground): VSCode Dark+ syntax highlight for code cells; docs: remove all See Also / Voir aussi sections
May 25, 2026 · +64/-369</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="441" cx="570.29" cy="1297.79" r="6.96" fill="#ec4899" stroke="#ffffff" stroke-width="2.23" opacity="0.9500" data-sp-name="m441" pointer-events="all"><title>FeurKing (feur25)
refractor(docs): sidebar repair
May 25, 2026 · +1/-398</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="442" cx="596.83" cy="1241.02" r="6.54" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.09" opacity="0.9500" data-sp-name="m442" pointer-events="all"><title>FeurKing (feur25)
feat: sera_doc decorator mapping set
May 28, 2026 · +167/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="443" cx="597.21" cy="1278.85" r="6.50" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.08" opacity="0.9500" data-sp-name="m443" pointer-events="all"><title>FeurKing (feur25)
feat(macros): split seraplot-macros into 6 modules + add #[model] proc-macro with inventory-based registry
May 29, 2026 · +148/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="444" cx="524.98" cy="1277.07" r="6.36" fill="#ec4899" stroke="#ffffff" stroke-width="2.04" opacity="0.9500" data-sp-name="m444" pointer-events="all"><title>FeurKing (feur25)
feat: 30 global statics untaged with python cfg to converted sera_bind
May 28, 2026 · +28/-71</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="445" cx="524.43" cy="1243.03" r="6.33" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.02" opacity="0.9500" data-sp-name="m445" pointer-events="all"><title>FeurKing (feur25)
feat(docs): inject per-variant code cells from chart_demo registry
May 25, 2026 · +88/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="446" cx="552.03" cy="1218.90" r="6.30" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.02" opacity="0.9500" data-sp-name="m446" pointer-events="all"><title>FeurKing (feur25)
fix(playground): dynamic WASM alias resolution from exports; bump 2.7.6
May 25, 2026 · +80/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="447" cx="587.21" cy="1224.59" r="6.13" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.96" opacity="0.9500" data-sp-name="m447" pointer-events="all"><title>FeurKing (feur25)
fix(playground): flatten code cell (no nested box), add variant aliases, fallback to buildCode for missing demos
May 25, 2026 · +28/-10</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="448" cx="550.55" cy="1300.81" r="6.11" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.96" opacity="0.9500" data-sp-name="m448" pointer-events="all"><title>FeurKing (feur25)
fix(playground): dynamic WASM alias resolution from exports
May 25, 2026 · +31/-3</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="449" cx="586.22" cy="1296.96" r="6.11" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.95" opacity="0.9500" data-sp-name="m449" pointer-events="all"><title>FeurKing (feur25)
chore: rebuild WASM with chartAliases() export
May 25, 2026 · +18/-15</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="450" cx="607.88" cy="1251.89" r="6.08" fill="#ec4899" stroke="#ffffff" stroke-width="1.95" opacity="0.9500" data-sp-name="m450" pointer-events="all"><title>FeurKing (feur25)
fix(playground): auto-extract variant from ID, remove alias table; fix(docs): gstack -&gt; grouped_stacked in bar.md
May 25, 2026 · +8/-20</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="451" cx="608.02" cy="1267.82" r="6.07" fill="#ec4899" stroke="#ffffff" stroke-width="1.94" opacity="0.9500" data-sp-name="m451" pointer-events="all"><title>FeurKing (feur25)
feat(playground): remove run button, reduce height to 420px, fix FR language visibility
May 25, 2026 · +2/-24</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="452" cx="600.88" cy="1293.79" r="6.01" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.92" opacity="0.9500" data-sp-name="m452" pointer-events="all"><title>FeurKing (feur25)
refractor(docs): sidebar repair
May 25, 2026 · +9/-8</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="453" cx="524.35" cy="1227.84" r="5.99" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.92" opacity="0.9500" data-sp-name="m453" pointer-events="all"><title>FeurKing (feur25)
fix(line): map x_labels to labels in build_line for single-series renderers
May 25, 2026 · +13/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="454" cx="561.54" cy="1310.97" r="5.98" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.91" opacity="0.9500" data-sp-name="m454" pointer-events="all"><title>FeurKing (feur25)
feat(wasm): export chartAliases() from WASM bindings
May 25, 2026 · +13/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="455" cx="563.45" cy="1208.99" r="5.94" fill="#ec4899" stroke="#ffffff" stroke-width="1.90" opacity="0.9500" data-sp-name="m455" pointer-events="all"><title>FeurKing (feur25)
fix(playground): suppress Monaco NLS worker CDN error
May 25, 2026 · +1/-8</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="456" cx="601.97" cy="1226.61" r="5.88" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.88" opacity="0.9500" data-sp-name="m456" pointer-events="all"><title>FeurKing (feur25)
fix(wasm): expose window.SeraplotWASM from seraplot-web.js
May 25, 2026 · +4/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="457" cx="522.68" cy="1292.00" r="5.86" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.88" opacity="0.9500" data-sp-name="m457" pointer-events="all"><title>FeurKing (feur25)
feat(wasm): export chartAliases() from WASM; fix(playground): use sp.chartAliases() for full alias coverage
May 25, 2026 · +3/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="458" cx="512.04" cy="1269.32" r="5.85" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.87" opacity="0.9500" data-sp-name="m458" pointer-events="all"><title>FeurKing (feur25)
build(wasm): rebuild seraplot-web.js with no-modules target and populated DEMO_REGISTRY
May 25, 2026 · +1/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="459" cx="511.76" cy="1251.15" r="5.85" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.87" opacity="0.9500" data-sp-name="m459" pointer-events="all"><title>FeurKing (feur25)
fix: replaced #[crate::ml_doc(...)] and repair compile with 0 errors
May 29, 2026 · +1/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="460" cx="537.73" cy="1214.35" r="5.82" fill="#ec4899" stroke="#ffffff" stroke-width="1.86" opacity="0.9500" data-sp-name="m460" pointer-events="all"><title>FeurKing (feur25)
fix(docs): remove duplicate about/sera-framework.md from SUMMARY.md
May 25, 2026 · +0/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="461" cx="902.82" cy="1263.54" r="18.22" fill="#2dd4bf" stroke="#ffffff" stroke-width="5.83" opacity="0.9500" data-sp-name="m461" pointer-events="all"><title>FeurKing (feur25)
docs: parameters elements redisplay with sub plot
June 5, 2026 · +31075/-11559</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="462" cx="934.25" cy="1263.54" r="10.34" fill="#ec4899" stroke="#ffffff" stroke-width="3.31" opacity="0.9500" data-sp-name="m462" pointer-events="all"><title>FeurKing (feur25)
docs: load chart aliases dynamically
June 5, 2026 · +75/-5690</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="463" cx="925.32" cy="1284.90" r="9.93" fill="#ec4899" stroke="#ffffff" stroke-width="3.18" opacity="0.9500" data-sp-name="m463" pointer-events="all"><title>FeurKing (feur25)
refactor(bindings): extract python root wrappers and finalize ffi-js cleanup
June 1, 2026 · +971/-3812</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="464" cx="904.94" cy="1294.11" r="9.55" fill="#ec4899" stroke="#ffffff" stroke-width="3.06" opacity="0.9500" data-sp-name="m464" pointer-events="all"><title>FeurKing (feur25)
feat: rewrite python bindings to skip only langage
June 5, 2026 · +270/-3673</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="465" cx="924.88" cy="1244.32" r="8.17" fill="#ec4899" stroke="#ffffff" stroke-width="2.61" opacity="0.9500" data-sp-name="m465" pointer-events="all"><title>FeurKing (feur25)
docs: refine telemetry and framework documentation
June 5, 2026 · +199/-1393</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="466" cx="885.68" cy="1287.13" r="8.06" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.58" opacity="0.9500" data-sp-name="m466" pointer-events="all"><title>FeurKing (feur25)
fix: load telemetry token from environment
June 5, 2026 · +1324/-134</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="467" cx="874.98" cy="1271.63" r="7.89" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.53" opacity="0.9500" data-sp-name="m467" pointer-events="all"><title>FeurKing (feur25)
feat: registry sera_register_fn for python commands &amp; api
June 1, 2026 · +636/-612</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="468" cx="908.49" cy="1235.41" r="7.60" fill="#ec4899" stroke="#ffffff" stroke-width="2.43" opacity="0.9500" data-sp-name="m468" pointer-events="all"><title>FeurKing (feur25)
docs: refresh telemetry and framework pages
June 5, 2026 · +179/-756</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="469" cx="876.35" cy="1253.80" r="7.11" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.27" opacity="0.9500" data-sp-name="m469" pointer-events="all"><title>FeurKing (feur25)
docs: improve documentation page ergonomics
June 5, 2026 · +321/-177</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="470" cx="891.27" cy="1238.00" r="6.93" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.22" opacity="0.9500" data-sp-name="m470" pointer-events="all"><title>FeurKing (feur25)
fix: remove cross_bindings empty script
June 5, 2026 · +370/-5</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="471" cx="874.96" cy="1237.36" r="6.52" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.09" opacity="0.9500" data-sp-name="m471" pointer-events="all"><title>FeurKing (feur25)
fix: repair docs variant aliases and playground snippets
June 6, 2026 · +115/-42</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="472" cx="897.14" cy="1222.81" r="6.47" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.07" opacity="0.9500" data-sp-name="m472" pointer-events="all"><title>FeurKing (feur25)
docs: parameters elements redisplay with sub plot
June 5, 2026 · +139/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="473" cx="861.70" cy="1260.91" r="6.29" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.01" opacity="0.9500" data-sp-name="m473" pointer-events="all"><title>FeurKing (feur25)
docs: parameters elements redisplay with sub plot
June 6, 2026 · +77/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="474" cx="922.79" cy="1227.58" r="5.82" fill="#ec4899" stroke="#ffffff" stroke-width="1.86" opacity="0.9500" data-sp-name="m474" pointer-events="all"><title>FeurKing (feur25)
docs: remarke telemetry and sera-framework md files
June 5, 2026 · +0/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="475" cx="1909.96" cy="1253.13" r="11.61" fill="#ec4899" stroke="#ffffff" stroke-width="3.72" opacity="0.9500" data-sp-name="m475" pointer-events="all"><title>FeurKing (feur25)
docs: doc in code remake
June 23, 2026 · +1459/-7945</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="476" cx="1933.05" cy="1253.13" r="8.60" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.75" opacity="0.9500" data-sp-name="m476" pointer-events="all"><title>FeurKing (feur25)
feat: building docs ml &amp; plot
June 24, 2026 · +2214/-10</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="477" cx="1924.23" cy="1270.49" r="7.98" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.55" opacity="0.9500" data-sp-name="m477" pointer-events="all"><title>FeurKing (feur25)
feat: docs inter ml methods set decorator
June 25, 2026 · +1085/-274</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="478" cx="2260.00" cy="1260.00" r="12.43" fill="#ec4899" stroke="#ffffff" stroke-width="3.98" opacity="0.9500" data-sp-name="m478" pointer-events="all"><title>FeurKing (feur25)
feat: alias registry, cross kernel sp.config
June 29, 2026 · +4927/-7283</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="479" cx="2941.46" cy="1259.38" r="12.81" fill="#2dd4bf" stroke="#ffffff" stroke-width="4.10" opacity="0.9500" data-sp-name="m479" pointer-events="all"><title>FeurKing (feur25)
docs(previews): generate the 50 missing per-variant preview files
July 17, 2026 · +13650/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="480" cx="2968.58" cy="1259.38" r="11.44" fill="#ec4899" stroke="#ffffff" stroke-width="3.66" opacity="0.9500" data-sp-name="m480" pointer-events="all"><title>FeurKing (feur25)
refactor(gradient): turn gradient variants into a chainable method, fix duplicate variants
July 18, 2026 · +473/-8395</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="481" cx="2956.30" cy="1280.92" r="10.47" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.35" opacity="0.9500" data-sp-name="m481" pointer-events="all"><title>FeurKing (feur25)
feat: add Chart post-construction method system (legend, export, interactivity, pages)
July 16, 2026 · +6108/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="482" cx="2956.29" cy="1238.10" r="10.25" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.28" opacity="0.9500" data-sp-name="m482" pointer-events="all"><title>FeurKing (feur25)
docs: backfill doc pages for 8 chart families missing from v2/src
July 17, 2026 · +5550/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="483" cx="2932.98" cy="1283.79" r="10.14" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.25" opacity="0.9500" data-sp-name="m483" pointer-events="all"><title>FeurKing (feur25)
fix(docs): register post-wordcloud families in chart_variants(), rework 8 shallow variants, fix Playground overflow/theme
July 18, 2026 · +3083/-2199</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="484" cx="2933.39" cy="1235.02" r="9.97" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.19" opacity="0.9500" data-sp-name="m484" pointer-events="all"><title>FeurKing (feur25)
docs: wire the 17 new variants into their chart pages, generate previews
July 17, 2026 · +4880/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="485" cx="2917.17" cy="1267.26" r="9.84" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.15" opacity="0.9500" data-sp-name="m485" pointer-events="all"><title>FeurKing (feur25)
docs: add per-variant Example/preview widget to 23 chart pages
July 17, 2026 · +4559/-20</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="486" cx="2913.07" cy="1245.09" r="9.82" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.14" opacity="0.9500" data-sp-name="m486" pointer-events="all"><title>FeurKing (feur25)
feat: add SeraDFrame native columnar dataframe
July 16, 2026 · +4536/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="487" cx="2911.21" cy="1288.39" r="9.23" fill="#ec4899" stroke="#ffffff" stroke-width="2.95" opacity="0.9500" data-sp-name="m487" pointer-events="all"><title>FeurKing (feur25)
refactor: extract chart-method, webapp, and data-frame logic out of the lib.rs monolith into dedicated modules
July 16, 2026 · +502/-2800</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="488" cx="2947.09" cy="1217.85" r="9.11" fill="#ec4899" stroke="#ffffff" stroke-width="2.92" opacity="0.9500" data-sp-name="m488" pointer-events="all"><title>FeurKing (feur25)
refactor: more dispatch tables, delete two dead-code modules, fix real bugs
July 19, 2026 · +196/-2897</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="489" cx="2946.62" cy="1301.03" r="8.96" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.87" opacity="0.9500" data-sp-name="m489" pointer-events="all"><title>FeurKing (feur25)
feat: add Canvas multi-chart composition module
July 16, 2026 · +2813/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="490" cx="2978.34" cy="1238.30" r="8.91" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.85" opacity="0.9500" data-sp-name="m490" pointer-events="all"><title>FeurKing (feur25)
docs: generate missing preview HTML for the 10 newer chart families
July 16, 2026 · +2730/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="491" cx="2978.56" cy="1280.36" r="8.91" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.85" opacity="0.9500" data-sp-name="m491" pointer-events="all"><title>FeurKing (feur25)
docs: add ML pages for classifier/estimator classes, metrics, preprocessing, distributed, GPU, and train/test split
July 16, 2026 · +2725/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="492" cx="2897.30" cy="1259.46" r="8.63" fill="#ec4899" stroke="#ffffff" stroke-width="2.76" opacity="0.9500" data-sp-name="m492" pointer-events="all"><title>FeurKing (feur25)
refactor: inventory-based chart-family registration, fix mojibake, split lib.rs, fix real bugs
July 19, 2026 · +989/-1276</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="493" cx="2915.07" cy="1223.92" r="8.56" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.74" opacity="0.9500" data-sp-name="m493" pointer-events="all"><title>FeurKing (feur25)
fix(ci): track docs/theme/seraplot-web.20260722.js referenced by book.toml
July 16, 2026 · +2158/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="494" cx="2924.92" cy="1303.63" r="8.40" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.69" opacity="0.9500" data-sp-name="m494" pointer-events="all"><title>FeurKing (feur25)
docs: rework introduction as an ecosystem overview, add chart Showcase gallery
July 16, 2026 · +1279/-633</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="495" cx="2967.36" cy="1219.68" r="8.36" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.67" opacity="0.9500" data-sp-name="m495" pointer-events="all"><title>FeurKing (feur25)
refactor(plot): split chart_input.rs (918 lines) into a model+logic subfolder
July 18, 2026 · +933/-918</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="496" cx="2966.43" cy="1299.74" r="8.01" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.56" opacity="0.9500" data-sp-name="m496" pointer-events="all"><title>FeurKing (feur25)
feat(build): make v2/src standalone-buildable, add missing seraplot-macros crate
July 18, 2026 · +1375/-15</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="497" cx="2990.18" cy="1254.06" r="7.92" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.53" opacity="0.9500" data-sp-name="m497" pointer-events="all"><title>FeurKing (feur25)
feat: add bubble3d, isosurface, mesh3d, streamtube 3D charts
July 16, 2026 · +1280/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="498" cx="2928.72" cy="1210.23" r="7.89" fill="#ec4899" stroke="#ffffff" stroke-width="2.53" opacity="0.9500" data-sp-name="m498" pointer-events="all"><title>FeurKing (feur25)
refactor(playground): add mapping dict -&gt; kwargs call action, dedupe job/dispatch code
July 18, 2026 · +88/-1161</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="499" cx="2893.81" cy="1278.54" r="7.89" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.52" opacity="0.9500" data-sp-name="m499" pointer-events="all"><title>FeurKing (feur25)
build(wasm): redeploy compiled JS/WASM bundle now that the wasm32 target builds again
July 16, 2026 · +1104/-137</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="500" cx="2893.15" cy="1240.70" r="7.70" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.46" opacity="0.9500" data-sp-name="m500" pointer-events="all"><title>FeurKing (feur25)
fix(ci): restore tools/, fixing mdbook.yml&#x27;s &quot;manifest path tools/Cargo.toml does not exist&quot;
July 18, 2026 · +1034/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="501" cx="2995.95" cy="1271.61" r="7.68" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.46" opacity="0.9500" data-sp-name="m501" pointer-events="all"><title>FeurKing (feur25)
fix(docs): 10 chart pages had no French translation at all — blank page in FR mode
July 17, 2026 · +1002/-11</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="502" cx="2896.04" cy="1222.72" r="7.63" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.44" opacity="0.9500" data-sp-name="m502" pointer-events="all"><title>FeurKing (feur25)
docs: add pages for arc diagram, chord, circle pack, correlogram, dendrogram, hive, orbita, pulse, sankey, venn charts
July 16, 2026 · +961/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="503" cx="2984.90" cy="1298.70" r="7.61" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.44" opacity="0.9500" data-sp-name="m503" pointer-events="all"><title>FeurKing (feur25)
docs: add Canvas Composition, Table, SeraDFrame, Web App pages
July 16, 2026 · +945/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="504" cx="2937.15" cy="1317.93" r="7.54" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.41" opacity="0.9500" data-sp-name="m504" pointer-events="all"><title>FeurKing (feur25)
feat: add plot web chart with groups fallback fix
July 16, 2026 · +869/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="505" cx="2986.10" cy="1220.60" r="7.53" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.41" opacity="0.9500" data-sp-name="m505" pointer-events="all"><title>FeurKing (feur25)
fix(docs): theme-aware API panel colors, missing brace bug, default theme
July 19, 2026 · +436/-424</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="506" cx="2906.51" cy="1307.44" r="7.52" fill="#ec4899" stroke="#ffffff" stroke-width="2.41" opacity="0.9500" data-sp-name="m506" pointer-events="all"><title>FeurKing (feur25)
docs(config): correct fabricated API references, remove unbuildable pages
July 17, 2026 · +253/-598</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="507" cx="2958.47" cy="1316.33" r="7.52" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.41" opacity="0.9500" data-sp-name="m507" pointer-events="all"><title>FeurKing (feur25)
feat: add Table data-engineering export helpers
July 16, 2026 · +849/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="508" cx="2959.39" cy="1202.72" r="7.50" fill="#ec4899" stroke="#ffffff" stroke-width="2.40" opacity="0.9500" data-sp-name="m508" pointer-events="all"><title>FeurKing (feur25)
refactor: remove dead code, consolidate duplicated 2-color lerp (6 -&gt; 1)
July 18, 2026 · +28/-805</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="509" cx="2997.58" cy="1237.35" r="7.47" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.39" opacity="0.9500" data-sp-name="m509" pointer-events="all"><title>FeurKing (feur25)
feat: add reactive web app framework (sp.App) with callback/websocket server
July 16, 2026 · +805/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="510" cx="2942.21" cy="1197.99" r="7.44" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.38" opacity="0.9500" data-sp-name="m510" pointer-events="all"><title>FeurKing (feur25)
feat(charts): add one new pattern-consistent variant to all 17 remaining 2D families
July 17, 2026 · +727/-50</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="511" cx="2892.63" cy="1296.52" r="7.26" fill="#ec4899" stroke="#ffffff" stroke-width="2.32" opacity="0.9500" data-sp-name="m511" pointer-events="all"><title>FeurKing (feur25)
feat(docs): make showcase page fully registry-driven, fix preview scrollbars
July 17, 2026 · +114/-504</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="512" cx="2911.30" cy="1205.62" r="7.25" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.32" opacity="0.9500" data-sp-name="m512" pointer-events="all"><title>FeurKing (feur25)
refactor: dictionary-dispatch cleanup, fix silent error swallowing across services/bindings
July 19, 2026 · +378/-231</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="513" cx="2880.09" cy="1266.89" r="7.24" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.32" opacity="0.9500" data-sp-name="m513" pointer-events="all"><title>FeurKing (feur25)
feat: add dendrogram chart
July 16, 2026 · +598/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="514" cx="2877.83" cy="1249.72" r="7.20" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.30" opacity="0.9500" data-sp-name="m514" pointer-events="all"><title>FeurKing (feur25)
feat(webapp): typed callback args, server push/timers, per-session state, basic auth
July 19, 2026 · +463/-106</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="515" cx="2999.66" cy="1288.96" r="7.18" fill="#ec4899" stroke="#ffffff" stroke-width="2.30" opacity="0.9500" data-sp-name="m515" pointer-events="all"><title>FeurKing (feur25)
refactor(violin): drop aurora/crystal/deluxe/rainbow variants, consolidate into shared dispatch
July 16, 2026 · +4/-554</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="516" cx="2976.90" cy="1314.47" r="7.18" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.30" opacity="0.9500" data-sp-name="m516" pointer-events="all"><title>FeurKing (feur25)
fix(docs): convert per-chart-page tab bars, strengthen mixed-token contrast
July 19, 2026 · +279/-278</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="517" cx="2919.89" cy="1321.39" r="7.18" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.30" opacity="0.9500" data-sp-name="m517" pointer-events="all"><title>FeurKing (feur25)
refactor: relocate root-level files into architecture, dispatch-table config()/apply_kwarg_chains, zero warnings
July 19, 2026 · +279/-276</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="518" cx="2978.27" cy="1204.86" r="7.17" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.30" opacity="0.9500" data-sp-name="m518" pointer-events="all"><title>FeurKing (feur25)
refactor(3d): register all 3D chart types in the inventory-based controller
July 16, 2026 · +343/-205</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="519" cx="3007.64" cy="1258.28" r="7.17" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.29" opacity="0.9500" data-sp-name="m519" pointer-events="all"><title>FeurKing (feur25)
docs(previews): generate parcats-highlight and plot-web-radial previews
July 17, 2026 · +546/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="520" cx="2925.59" cy="1192.58" r="7.16" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.29" opacity="0.9500" data-sp-name="m520" pointer-events="all"><title>FeurKing (feur25)
docs(canvas): document all 12 drawing primitives individually
July 17, 2026 · +520/-15</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="521" cx="2879.64" cy="1229.24" r="7.14" fill="#ec4899" stroke="#ffffff" stroke-width="2.28" opacity="0.9500" data-sp-name="m521" pointer-events="all"><title>FeurKing (feur25)
refactor(plot): delete dead generic.rs, remove unused violin params, iterator-ize dashboard loops
July 19, 2026 · +0/-522</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="522" cx="2878.14" cy="1287.15" r="7.12" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.28" opacity="0.9500" data-sp-name="m522" pointer-events="all"><title>FeurKing (feur25)
feat(icicle): add radial variant, the icicle/sunburst duality
July 17, 2026 · +511/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="523" cx="2948.86" cy="1330.96" r="7.10" fill="#ec4899" stroke="#ffffff" stroke-width="2.27" opacity="0.9500" data-sp-name="m523" pointer-events="all"><title>FeurKing (feur25)
docs: remove Sera Framework, API Reference, and telemetry pages
July 17, 2026 · +0/-495</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="524" cx="2894.09" cy="1205.23" r="7.09" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.27" opacity="0.9500" data-sp-name="m524" pointer-events="all"><title>FeurKing (feur25)
feat(canvas): arc/wedge/ribbon/polar/radial_gradient primitives for radial compositions
July 19, 2026 · +483/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="525" cx="3003.59" cy="1220.99" r="7.08" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.27" opacity="0.9500" data-sp-name="m525" pointer-events="all"><title>FeurKing (feur25)
feat: add circle pack chart
July 16, 2026 · +479/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="526" cx="3012.52" cy="1277.64" r="7.07" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.26" opacity="0.9500" data-sp-name="m526" pointer-events="all"><title>FeurKing (feur25)
feat: add icicle chart
July 16, 2026 · +470/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="527" cx="2890.17" cy="1313.52" r="7.03" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.25" opacity="0.9500" data-sp-name="m527" pointer-events="all"><title>FeurKing (feur25)
fix(config-docs): playground full-width layout, dead global-theme bug, and a dozen fabricated examples
July 18, 2026 · +248/-197</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="528" cx="2954.71" cy="1185.96" r="7.02" fill="#ec4899" stroke="#ffffff" stroke-width="2.25" opacity="0.9500" data-sp-name="m528" pointer-events="all"><title>FeurKing (feur25)
refactor(scatter): drop deluxe/galaxy/nova variants, consolidate into shared dispatch
July 16, 2026 · +9/-429</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="529" cx="3014.15" cy="1242.52" r="7.00" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.24" opacity="0.9500" data-sp-name="m529" pointer-events="all"><title>FeurKing (feur25)
feat: add sankey diagram chart
July 16, 2026 · +425/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="530" cx="3000.80" cy="1305.99" r="7.00" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.24" opacity="0.9500" data-sp-name="m530" pointer-events="all"><title>FeurKing (feur25)
refactor(registry): wire new chart families, SeraDFrame/Table, and webapp modules into the alias/doc/fn registries
July 16, 2026 · +409/-13</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="531" cx="2903.12" cy="1324.51" r="7.00" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.24" opacity="0.9500" data-sp-name="m531" pointer-events="all"><title>FeurKing (feur25)
docs: author plot_web doc page from Rust config/variant source
July 17, 2026 · +422/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="532" cx="2931.09" cy="1334.23" r="6.97" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.23" opacity="0.9500" data-sp-name="m532" pointer-events="all"><title>FeurKing (feur25)
feat: add pulse chart
July 16, 2026 · +403/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="533" cx="2969.45" cy="1329.78" r="6.96" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.23" opacity="0.9500" data-sp-name="m533" pointer-events="all"><title>FeurKing (feur25)
fix: Ridge silent zero-coefficients on singular matrix; surface swallowed errors across the crate
July 19, 2026 · +259/-138</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="534" cx="2995.25" cy="1205.85" r="6.95" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.22" opacity="0.9500" data-sp-name="m534" pointer-events="all"><title>FeurKing (feur25)
feat(charts,dframe): 5 new dream chainable chart methods, a texture theme, and 3 SeraDFrame gaps closed
July 18, 2026 · +381/-7</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="535" cx="2971.16" cy="1189.45" r="6.92" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.21" opacity="0.9500" data-sp-name="m535" pointer-events="all"><title>FeurKing (feur25)
feat: add hexbin chart
July 16, 2026 · +370/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="536" cx="2864.45" cy="1260.18" r="6.91" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.21" opacity="0.9500" data-sp-name="m536" pointer-events="all"><title>FeurKing (feur25)
feat(stackplot): add normalized (100%-stacked) variant
July 17, 2026 · +362/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="537" cx="2909.10" cy="1188.73" r="6.90" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.21" opacity="0.9500" data-sp-name="m537" pointer-events="all"><title>FeurKing (feur25)
feat(gantt): add gradient variant, colored by task duration
July 17, 2026 · +359/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="538" cx="2938.18" cy="1181.26" r="6.89" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.20" opacity="0.9500" data-sp-name="m538" pointer-events="all"><title>FeurKing (feur25)
feat: add scatter plot matrix chart
July 16, 2026 · +351/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="539" cx="2878.81" cy="1212.35" r="6.89" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.20" opacity="0.9500" data-sp-name="m539" pointer-events="all"><title>FeurKing (feur25)
feat(eventplot): add gradient variant, colored by time position
July 17, 2026 · +347/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="540" cx="2864.75" cy="1276.85" r="6.89" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.20" opacity="0.9500" data-sp-name="m540" pointer-events="all"><title>FeurKing (feur25)
feat(scatterternary): add bubble variant, size-encoded by color_values
July 17, 2026 · +349/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="541" cx="2876.37" cy="1303.95" r="6.89" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.20" opacity="0.9500" data-sp-name="m541" pointer-events="all"><title>FeurKing (feur25)
feat: add gantt chart
July 16, 2026 · +348/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="542" cx="2865.35" cy="1238.25" r="6.88" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.20" opacity="0.9500" data-sp-name="m542" pointer-events="all"><title>FeurKing (feur25)
feat: add chord diagram chart
July 16, 2026 · +343/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="543" cx="2992.67" cy="1320.62" r="6.86" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.20" opacity="0.9500" data-sp-name="m543" pointer-events="all"><title>FeurKing (feur25)
feat(dframe): 10 new SeraDFrame methods closing real pandas/polars gaps
July 19, 2026 · +335/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="544" cx="3023.27" cy="1264.73" r="6.86" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.19" opacity="0.9500" data-sp-name="m544" pointer-events="all"><title>FeurKing (feur25)
feat(splom): add density variant, alpha-blended overplotting
July 17, 2026 · +331/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="545" cx="3015.77" cy="1294.12" r="6.85" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.19" opacity="0.9500" data-sp-name="m545" pointer-events="all"><title>FeurKing (feur25)
feat: add ternary scatter chart
July 16, 2026 · +328/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="546" cx="2914.71" cy="1337.49" r="6.85" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.19" opacity="0.9500" data-sp-name="m546" pointer-events="all"><title>FeurKing (feur25)
feat(hexbin): add spaced variant, 72%-scale cells with visible gaps
July 17, 2026 · +325/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="547" cx="2987.82" cy="1190.98" r="6.79" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.17" opacity="0.9500" data-sp-name="m547" pointer-events="all"><title>FeurKing (feur25)
feat: add parallel categories chart
July 16, 2026 · +294/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="548" cx="3019.35" cy="1226.67" r="6.79" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.17" opacity="0.9500" data-sp-name="m548" pointer-events="all"><title>FeurKing (feur25)
feat: add zoomable sunburst variant
July 16, 2026 · +293/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="549" cx="2920.37" cy="1176.59" r="6.78" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.17" opacity="0.9500" data-sp-name="m549" pointer-events="all"><title>FeurKing (feur25)
feat: add cosmos wordcloud variant
July 16, 2026 · +287/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="550" cx="2864.86" cy="1221.25" r="6.78" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.17" opacity="0.9500" data-sp-name="m550" pointer-events="all"><title>FeurKing (feur25)
feat(dframe): generic chainable-alias codegen, chunk downsampling bridge, resample/first/last
July 18, 2026 · +197/-90</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="551" cx="2862.50" cy="1293.24" r="6.78" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.17" opacity="0.9500" data-sp-name="m551" pointer-events="all"><title>FeurKing (feur25)
feat: add eventplot chart
July 16, 2026 · +286/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="552" cx="2892.54" cy="1188.56" r="6.78" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.17" opacity="0.9500" data-sp-name="m552" pointer-events="all"><title>FeurKing (feur25)
feat: add stackplot and streamgraph chart
July 16, 2026 · +284/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="553" cx="2960.03" cy="1343.46" r="6.78" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.17" opacity="0.9500" data-sp-name="m553" pointer-events="all"><title>FeurKing (feur25)
docs: wire new chart pages into navigation, document new Chart post-construction methods, update variant rail theme scripts
July 16, 2026 · +221/-63</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="554" cx="2942.39" cy="1346.39" r="6.75" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.16" opacity="0.9500" data-sp-name="m554" pointer-events="all"><title>FeurKing (feur25)
feat: add hive plot chart
July 16, 2026 · +267/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="555" cx="2985.09" cy="1335.25" r="6.73" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.15" opacity="0.9500" data-sp-name="m555" pointer-events="all"><title>FeurKing (feur25)
feat: add venn diagram chart
July 16, 2026 · +259/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="556" cx="3011.79" cy="1206.46" r="6.72" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.15" opacity="0.9500" data-sp-name="m556" pointer-events="all"><title>FeurKing (feur25)
feat: add orbita chart
July 16, 2026 · +255/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="557" cx="3029.24" cy="1249.41" r="6.70" fill="#ec4899" stroke="#ffffff" stroke-width="2.15" opacity="0.9500" data-sp-name="m557" pointer-events="all"><title>FeurKing (feur25)
refactor(line): drop neon variant, consolidate into shared dispatch
July 16, 2026 · +28/-217</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="558" cx="2887.44" cy="1329.91" r="6.70" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.14" opacity="0.9500" data-sp-name="m558" pointer-events="all"><title>FeurKing (feur25)
feat: add shared Canvas2D pan/zoom rendering engine with touch and keyboard accessibility support
July 16, 2026 · +244/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="559" cx="2965.99" cy="1173.79" r="6.69" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.14" opacity="0.9500" data-sp-name="m559" pointer-events="all"><title>FeurKing (feur25)
feat: add polar heatmap variant
July 16, 2026 · +239/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="560" cx="2852.66" cy="1248.69" r="6.67" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.14" opacity="0.9500" data-sp-name="m560" pointer-events="all"><title>FeurKing (feur25)
feat: add correlogram chart
July 16, 2026 · +229/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="561" cx="2878.00" cy="1195.95" r="6.66" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.13" opacity="0.9500" data-sp-name="m561" pointer-events="all"><title>FeurKing (feur25)
fix(docs): 9 chart pages had an untranslated French half — missing Example, English labels throughout
July 17, 2026 · +175/-46</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="562" cx="2950.17" cy="1170.06" r="6.64" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.12" opacity="0.9500" data-sp-name="m562" pointer-events="all"><title>FeurKing (feur25)
feat(dframe): 5 big-data-oriented SeraDFrame methods, new bigdata.rs module, honest benchmark vs pandas/polars
July 18, 2026 · +209/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="563" cx="3028.91" cy="1280.09" r="6.63" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.12" opacity="0.9500" data-sp-name="m563" pointer-events="all"><title>FeurKing (feur25)
feat(charts,dframe): 3 more dream chainable methods, 6-tab interactive dev mode, 6 more SeraDFrame features
July 18, 2026 · +201/-8</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="564" cx="2874.48" cy="1320.21" r="6.61" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.11" opacity="0.9500" data-sp-name="m564" pointer-events="all"><title>FeurKing (feur25)
feat: add arc diagram chart
July 16, 2026 · +197/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="565" cx="3016.68" cy="1310.44" r="6.61" fill="#ec4899" stroke="#ffffff" stroke-width="2.11" opacity="0.9500" data-sp-name="m565" pointer-events="all"><title>FeurKing (feur25)
refactor(radar): drop deluxe variant, consolidate into shared dispatch
July 16, 2026 · +1/-196</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="566" cx="2850.51" cy="1268.79" r="6.59" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.11" opacity="0.9500" data-sp-name="m566" pointer-events="all"><title>FeurKing (feur25)
docs(canvas): spiral, sunburst and radial-network gallery examples
July 19, 2026 · +190/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="567" cx="2925.53" cy="1349.68" r="6.57" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.10" opacity="0.9500" data-sp-name="m567" pointer-events="all"><title>FeurKing (feur25)
feat: add LTTB decimation engine for large dataset downsampling
July 16, 2026 · +181/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="568" cx="3004.03" cy="1192.01" r="6.56" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.10" opacity="0.9500" data-sp-name="m568" pointer-events="all"><title>FeurKing (feur25)
feat: wire colorscale support into bubble(gradient) and finalize variant dispatch for bar/candlestick/heatmap/histogram/lollipop/parallel/wordcloud
July 16, 2026 · +126/-51</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="569" cx="2898.90" cy="1341.22" r="6.52" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.09" opacity="0.9500" data-sp-name="m569" pointer-events="all"><title>FeurKing (feur25)
fix(dbscan): guard against usize overflow with extreme coordinates and eps&lt;=0, add exact O(n^2) fallback for degenerate grids
July 16, 2026 · +139/-20</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="570" cx="2981.94" cy="1175.90" r="6.52" fill="#ec4899" stroke="#ffffff" stroke-width="2.09" opacity="0.9500" data-sp-name="m570" pointer-events="all"><title>FeurKing (feur25)
refactor(boxplot): drop rainbow variant, consolidate palette handling
July 16, 2026 · +42/-115</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="571" cx="3008.52" cy="1324.20" r="6.51" fill="#ec4899" stroke="#ffffff" stroke-width="2.08" opacity="0.9500" data-sp-name="m571" pointer-events="all"><title>FeurKing (feur25)
refactor(ridgeline): drop deluxe variant, consolidate into shared dispatch
July 16, 2026 · +1/-153</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="572" cx="2932.57" cy="1165.98" r="6.50" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.08" opacity="0.9500" data-sp-name="m572" pointer-events="all"><title>FeurKing (feur25)
feat(chart-input): extend ChartArgs/ChartOpts with fields required by the new chart families (edges, meshes, isosurface field, tube/cone/voxel sizing, category_series)
July 16, 2026 · +147/-5</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="573" cx="2904.60" cy="1173.08" r="6.50" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.08" opacity="0.9500" data-sp-name="m573" pointer-events="all"><title>FeurKing (feur25)
refactor(data): split dframe/ (23 files, flat) into 7 subfolders by concern
July 18, 2026 · +79/-70</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="574" cx="2864.28" cy="1205.15" r="6.45" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.06" opacity="0.9500" data-sp-name="m574" pointer-events="all"><title>FeurKing (feur25)
docs(dframe): replace hand-written method lists with doc-in-code tables
July 17, 2026 · +70/-59</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="575" cx="2861.06" cy="1309.28" r="6.44" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.06" opacity="0.9500" data-sp-name="m575" pointer-events="all"><title>FeurKing (feur25)
feat : create CODE_OF_CONDUCT.md
July 19, 2026 · +128/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="576" cx="2851.39" cy="1230.06" r="6.43" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.06" opacity="0.9500" data-sp-name="m576" pointer-events="all"><title>FeurKing (feur25)
feat(docgen): extract SeraDFrame/Table method docs into the ml registry
July 17, 2026 · +120/-3</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="577" cx="2975.43" cy="1348.04" r="6.42" fill="#ec4899" stroke="#ffffff" stroke-width="2.05" opacity="0.9500" data-sp-name="m577" pointer-events="all"><title>FeurKing (feur25)
refactor(sunburst): drop flame/rainbow variants, wire zoomable variant into dispatch
July 16, 2026 · +10/-108</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="578" cx="3033.64" cy="1234.03" r="6.41" fill="#1e3a8a" stroke="#ffffff" stroke-width="2.05" opacity="0.9500" data-sp-name="m578" pointer-events="all"><title>FeurKing (feur25)
fix(docs): pair --sp-text with sidebar-fg, theme the ticket-rail and playground chrome
July 19, 2026 · +58/-58</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="579" cx="2848.99" cy="1284.58" r="6.39" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.04" opacity="0.9500" data-sp-name="m579" pointer-events="all"><title>FeurKing (feur25)
docs(canvas): document the new voronoi() primitive with a live example
July 17, 2026 · +109/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="580" cx="3026.63" cy="1212.37" r="6.38" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.04" opacity="0.9500" data-sp-name="m580" pointer-events="all"><title>FeurKing (feur25)
feat(canvas): add voronoi() for bounded cell-based organic layouts
July 17, 2026 · +104/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="581" cx="3031.79" cy="1295.71" r="6.37" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.04" opacity="0.9500" data-sp-name="m581" pointer-events="all"><title>FeurKing (feur25)
fix(chart-methods): make colorbar() robust to prior chained methods, add heatify()
July 17, 2026 · +95/-6</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="582" cx="3039.10" cy="1261.91" r="6.34" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.03" opacity="0.9500" data-sp-name="m582" pointer-events="all"><title>FeurKing (feur25)
fix(a11y): add ARIA roles/titles to shared SVG helpers, fix truncate() char-boundary panic, add WCAG-compliant accessible palette
July 16, 2026 · +84/-8</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="583" cx="3000.82" cy="1337.90" r="6.34" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.03" opacity="0.9500" data-sp-name="m583" pointer-events="all"><title>FeurKing (feur25)
perf(dframe): FxHasher on every string-keyed hot path, branchless sum/mean fast path
July 18, 2026 · +70/-21</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="584" cx="2910.10" cy="1352.83" r="6.29" fill="#ec4899" stroke="#ffffff" stroke-width="2.01" opacity="0.9500" data-sp-name="m584" pointer-events="all"><title>FeurKing (feur25)
docs: remove quick start md in doc
July 19, 2026 · +3/-75</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="585" cx="2997.52" cy="1177.69" r="6.29" fill="#ec4899" stroke="#ffffff" stroke-width="2.01" opacity="0.9500" data-sp-name="m585" pointer-events="all"><title>FeurKing (feur25)
refactor(tools): remove dead code in gen_previews.rs
July 18, 2026 · +1/-76</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="586" cx="2953.33" cy="1357.92" r="6.27" fill="#1e3a8a" stroke="#ffffff" stroke-width="2.01" opacity="0.9500" data-sp-name="m586" pointer-events="all"><title>FeurKing (feur25)
fix(a11y): add role=&quot;group&quot; to 31 chart families that build their svg tag manually
July 16, 2026 · +36/-36</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="587" cx="2879.00" cy="1180.17" r="6.27" fill="#1e3a8a" stroke="#ffffff" stroke-width="2.01" opacity="0.9500" data-sp-name="m587" pointer-events="all"><title>FeurKing (feur25)
fix(a11y): raise axis-line contrast to WCAG 1.4.11 non-text minimum (1.48:1 -&gt; 4.83:1)
July 16, 2026 · +36/-36</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="588" cx="2917.78" cy="1160.88" r="6.26" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.00" opacity="0.9500" data-sp-name="m588" pointer-events="all"><title>FeurKing (feur25)
docs(intro): replace line-count metrics with controller/config walkthrough
July 17, 2026 · +44/-26</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="589" cx="2851.04" cy="1213.35" r="6.26" fill="#1e3a8a" stroke="#ffffff" stroke-width="2.00" opacity="0.9500" data-sp-name="m589" pointer-events="all"><title>FeurKing (feur25)
fix(a11y): add pause control and prefers-reduced-motion support to slideshow (WCAG 2.2.2), add ARIA landmarks
July 16, 2026 · +34/-34</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="590" cx="2848.27" cy="1300.39" r="6.26" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.00" opacity="0.9500" data-sp-name="m590" pointer-events="all"><title>FeurKing (feur25)
feat : Update issue templates
July 19, 2026 · +68/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="591" cx="2936.34" cy="1361.07" r="6.25" fill="#ec4899" stroke="#ffffff" stroke-width="2.00" opacity="0.9500" data-sp-name="m591" pointer-events="all"><title>FeurKing (feur25)
fix: sp.config()&#x27;s global options were silent no-ops -- Chart&#x27;s real PyO3 constructor bypassed Chart::new() entirely
July 19, 2026 · +12/-54</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="592" cx="2839.60" cy="1257.52" r="6.22" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.99" opacity="0.9500" data-sp-name="m592" pointer-events="all"><title>FeurKing (feur25)
feat: rotate lollipop x-axis labels when crowded (&gt;=8 ticks), wire shared Decimator into area/multiline
July 16, 2026 · +47/-10</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="593" cx="2961.12" cy="1158.77" r="6.22" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.99" opacity="0.9500" data-sp-name="m593" pointer-events="all"><title>FeurKing (feur25)
feat(parcats): add Highlight variant — dominant-flow emphasis
July 17, 2026 · +50/-7</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="594" cx="2872.80" cy="1335.81" r="6.20" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.99" opacity="0.9500" data-sp-name="m594" pointer-events="all"><title>FeurKing (feur25)
feat(3d): add mesh3d canvas renderer, ARIA labeling, and Safari backdrop-filter fallback
July 16, 2026 · +47/-7</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="595" cx="3019.65" cy="1192.76" r="6.20" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.98" opacity="0.9500" data-sp-name="m595" pointer-events="all"><title>FeurKing (feur25)
fix(canvas): center-scale preview HTML via flex instead of shrinking the document box
July 19, 2026 · +26/-26</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="596" cx="2990.80" cy="1349.99" r="6.19" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.98" opacity="0.9500" data-sp-name="m596" pointer-events="all"><title>FeurKing (feur25)
fix: register ML estimator functions (linear/tree/svm/neighbors/...) as callable from Python
July 16, 2026 · +50/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="597" cx="2839.53" cy="1240.02" r="6.18" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.98" opacity="0.9500" data-sp-name="m597" pointer-events="all"><title>FeurKing (feur25)
docs: add preview iframe to thin variant-redirector chart pages
July 17, 2026 · +42/-7</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="598" cx="2944.13" cy="1155.57" r="6.18" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.98" opacity="0.9500" data-sp-name="m598" pointer-events="all"><title>FeurKing (feur25)
fix(kmeans): pad centroid vector to full k*dims when k-means++ init exhausts variance early
July 16, 2026 · +45/-3</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="599" cx="2976.15" cy="1161.45" r="6.17" fill="#ec4899" stroke="#ffffff" stroke-width="1.97" opacity="0.9500" data-sp-name="m599" pointer-events="all"><title>FeurKing (feur25)
fix: replace unchecked byte-slice label truncation with char-boundary-safe truncate() in funnel/waterfall/slope/dumbbell
July 16, 2026 · +18/-28</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="600" cx="3044.40" cy="1245.13" r="6.16" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.97" opacity="0.9500" data-sp-name="m600" pointer-events="all"><title>FeurKing (feur25)
refactor: group plot/ml/data under services/ as SeraPlot/SeraML/SeraDFrame product areas
July 18, 2026 · +23/-22</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="601" cx="2884.11" cy="1346.01" r="6.15" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.97" opacity="0.9500" data-sp-name="m601" pointer-events="all"><title>FeurKing (feur25)
fix(docs): fix real contrast failures in rust theme (measured, not eyeballed)
July 19, 2026 · +24/-17</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="602" cx="3044.12" cy="1276.42" r="6.14" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.96" opacity="0.9500" data-sp-name="m602" pointer-events="all"><title>FeurKing (feur25)
feat: extend Python Chart wrapper for new chart methods and webapp integration
July 16, 2026 · +39/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="603" cx="2889.60" cy="1169.19" r="6.12" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.96" opacity="0.9500" data-sp-name="m603" pointer-events="all"><title>FeurKing (feur25)
fix(a11y): add lang, skip-to-content heading, prefers-contrast support, and aria-label fallback for data points
July 16, 2026 · +25/-10</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="604" cx="2863.64" cy="1189.74" r="6.11" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.95" opacity="0.9500" data-sp-name="m604" pointer-events="all"><title>FeurKing (feur25)
fix(a11y): rebuild Chart.a11y() svg tag insertion instead of naive string prefix replace
July 16, 2026 · +26/-7</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="605" cx="3032.24" cy="1311.04" r="6.09" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.95" opacity="0.9500" data-sp-name="m605" pointer-events="all"><title>FeurKing (feur25)
refactor: move cloud/ and canvas/ into services/plot/ (cloud renamed by evidence, canvas renamed to dashboard)
July 18, 2026 · +15/-15</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="606" cx="2859.54" cy="1324.62" r="6.08" fill="#ec4899" stroke="#ffffff" stroke-width="1.95" opacity="0.9500" data-sp-name="m606" pointer-events="all"><title>FeurKing (feur25)
fix(docs): stop the bottom-docked API panel from covering the sidebar
July 17, 2026 · +9/-20</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="607" cx="3023.99" cy="1324.18" r="6.08" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.95" opacity="0.9500" data-sp-name="m607" pointer-events="all"><title>FeurKing (feur25)
feat(docs): render doc-in-code method tables via data-sp-data-table
July 17, 2026 · +28/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="608" cx="2968.10" cy="1361.52" r="6.05" fill="#ec4899" stroke="#ffffff" stroke-width="1.94" opacity="0.9500" data-sp-name="m608" pointer-events="all"><title>FeurKing (feur25)
refactor(build): consolidate docgen/ (root + plot/docgen + ml/docgen) into docs/gen/
July 18, 2026 · +10/-13</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="609" cx="3039.87" cy="1220.03" r="6.04" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.93" opacity="0.9500" data-sp-name="m609" pointer-events="all"><title>FeurKing (feur25)
feat : Create LICENSE MIT (#1)
July 19, 2026 · +21/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="610" cx="2836.58" cy="1275.61" r="6.04" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.93" opacity="0.9500" data-sp-name="m610" pointer-events="all"><title>FeurKing (feur25)
feat : Create SECURITY.md (#2)
July 19, 2026 · +21/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="611" cx="2920.18" cy="1364.21" r="6.03" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.93" opacity="0.9500" data-sp-name="m611" pointer-events="all"><title>FeurKing (feur25)
fix(canvas): center-scale preview HTML via flex instead of shrinking the document box
July 19, 2026 · +13/-7</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="612" cx="3012.64" cy="1179.17" r="6.02" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.93" opacity="0.9500" data-sp-name="m612" pointer-events="all"><title>FeurKing (feur25)
fix(a11y): guard against missing svg in shared hover script, add keyboard navigation and focus-triggered tooltip with aria-live
July 16, 2026 · +17/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="613" cx="2895.29" cy="1356.21" r="6.02" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.93" opacity="0.9500" data-sp-name="m613" pointer-events="all"><title>FeurKing (feur25)
docs(nav): move SeraDFrame/Table out of SeraPlot section, list new charts
July 17, 2026 · +16/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="614" cx="2991.45" cy="1163.77" r="6.02" fill="#ec4899" stroke="#ffffff" stroke-width="1.93" opacity="0.9500" data-sp-name="m614" pointer-events="all"><title>FeurKing (feur25)
refactor(ml): drop private r2_score duplicate in ols.rs, use metrics::regression::r2_score
July 18, 2026 · +2/-16</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="615" cx="3016.04" cy="1337.64" r="6.01" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.92" opacity="0.9500" data-sp-name="m615" pointer-events="all"><title>FeurKing (feur25)
fix(docs): render dynamic lang-dependent widgets per their own lang-en/lang-fr div
July 17, 2026 · +10/-7</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="616" cx="2902.95" cy="1157.80" r="6.00" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.92" opacity="0.9500" data-sp-name="m616" pointer-events="all"><title>FeurKing (feur25)
fix(docs): white-on-black alias/signature pills in the API panel and chart cards
July 19, 2026 · +8/-8</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="617" cx="2929.22" cy="1150.97" r="5.99" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.92" opacity="0.9500" data-sp-name="m617" pointer-events="all"><title>FeurKing (feur25)
fix(a11y): add ARIA region/group landmarks and iframe titles to Canvas.grid() output
July 16, 2026 · +10/-5</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="618" cx="2850.63" cy="1198.24" r="5.99" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.92" opacity="0.9500" data-sp-name="m618" pointer-events="all"><title>FeurKing (feur25)
fix(a11y): raise histogram axis tick contrast to WCAG AA (2.54:1 -&gt; 4.83:1)
July 16, 2026 · +7/-7</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="619" cx="2838.50" cy="1221.82" r="5.99" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.92" opacity="0.9500" data-sp-name="m619" pointer-events="all"><title>FeurKing (feur25)
fix(a11y): emit svg title and role=group in the default scatter/line renderers
July 16, 2026 · +10/-4</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="620" cx="3046.33" cy="1291.24" r="5.97" fill="#ec4899" stroke="#ffffff" stroke-width="1.91" opacity="0.9500" data-sp-name="m620" pointer-events="all"><title>FeurKing (feur25)
feat: docs showcase remove useless section
July 19, 2026 · +4/-8</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="621" cx="2847.08" cy="1315.43" r="5.95" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.90" opacity="0.9500" data-sp-name="m621" pointer-events="all"><title>FeurKing (feur25)
fix(a11y): always emit svg &lt;title&gt;, change svg role from img to group
July 16, 2026 · +5/-5</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="622" cx="3033.42" cy="1198.76" r="5.95" fill="#ec4899" stroke="#ffffff" stroke-width="1.90" opacity="0.9500" data-sp-name="m622" pointer-events="all"><title>FeurKing (feur25)
fix(docs): remove blue pill override on registry-table code spans
July 17, 2026 · +0/-10</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="623" cx="2835.72" cy="1292.03" r="5.94" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.90" opacity="0.9500" data-sp-name="m623" pointer-events="all"><title>FeurKing (feur25)
fix(docs): API panel variant rail fell back to showing parameter types
July 17, 2026 · +6/-3</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="624" cx="2982.91" cy="1362.75" r="5.93" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.90" opacity="0.9500" data-sp-name="m624" pointer-events="all"><title>FeurKing (feur25)
fix(docs): resolve WASM asset base path via document.currentScript.src
July 17, 2026 · +6/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="625" cx="3049.72" cy="1231.14" r="5.93" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.90" opacity="0.9500" data-sp-name="m625" pointer-events="all"><title>FeurKing (feur25)
refactor(data): group dataset.rs/loader.rs into data/generic/
July 18, 2026 · +5/-3</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="626" cx="3053.45" cy="1257.06" r="5.93" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.90" opacity="0.9500" data-sp-name="m626" pointer-events="all"><title>FeurKing (feur25)
docs: remove quick start md in doc
July 19, 2026 · +4/-4</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="627" cx="2947.07" cy="1371.62" r="5.92" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.89" opacity="0.9500" data-sp-name="m627" pointer-events="all"><title>FeurKing (feur25)
fix(wasm): gate SeraDFrame/Table/Canvas modules behind the python feature
July 16, 2026 · +6/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="628" cx="3005.61" cy="1352.26" r="5.92" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.89" opacity="0.9500" data-sp-name="m628" pointer-events="all"><title>FeurKing (feur25)
fix(docs): contain wide tables in their own scroll box instead of overflowing the page
July 16, 2026 · +7/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="629" cx="2905.67" cy="1367.26" r="5.92" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.89" opacity="0.9500" data-sp-name="m629" pointer-events="all"><title>FeurKing (feur25)
fix(docs): stop duplicating the per-variant Signature/Aliases/Code/Preview block
July 17, 2026 · +7/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="630" cx="2864.89" cy="1174.89" r="5.91" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.89" opacity="0.9500" data-sp-name="m630" pointer-events="all"><title>FeurKing (feur25)
fix(lollipop,bullet): 3 more chart_demo strings sent shapes the renderer never reads
July 17, 2026 · +3/-3</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="631" cx="3006.59" cy="1165.65" r="5.91" fill="#ec4899" stroke="#ffffff" stroke-width="1.89" opacity="0.9500" data-sp-name="m631" pointer-events="all"><title>FeurKing (feur25)
refactor: remove python/ stub, was just a 2-line re-export indirection
July 18, 2026 · +1/-5</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="632" cx="2827.43" cy="1248.79" r="5.88" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.88" opacity="0.9500" data-sp-name="m632" pointer-events="all"><title>FeurKing (feur25)
fix(a11y): raise gauge min/max label contrast to WCAG AA (2.54:1 -&gt; 4.83:1)
July 16, 2026 · +2/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="633" cx="3046.20" cy="1305.97" r="5.88" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.88" opacity="0.9500" data-sp-name="m633" pointer-events="all"><title>FeurKing (feur25)
feat(dumbbell): wire shared Decimator for max_points downsampling
July 16, 2026 · +4/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="634" cx="2954.86" cy="1145.17" r="5.88" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.88" opacity="0.9500" data-sp-name="m634" pointer-events="all"><title>FeurKing (feur25)
docs(a11y): correct .a11y() docs to reflect role=group, not role=img
July 16, 2026 · +2/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="635" cx="2826.50" cy="1264.78" r="5.88" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.88" opacity="0.9500" data-sp-name="m635" pointer-events="all"><title>FeurKing (feur25)
fix(docs): correct WASM asset path resolution (theme/ -&gt; docs/theme/)
July 16, 2026 · +2/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="636" cx="2858.28" cy="1339.41" r="5.88" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.88" opacity="0.9500" data-sp-name="m636" pointer-events="all"><title>FeurKing (feur25)
fix(correlogram,orbita): chart_demo used a flat matrix, silently rendering blank
July 17, 2026 · +2/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="637" cx="2875.42" cy="1164.68" r="5.88" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.88" opacity="0.9500" data-sp-name="m637" pointer-events="all"><title>FeurKing (feur25)
fix(docs): plot-web radial tab pointed at the scatter preview
July 17, 2026 · +2/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="638" cx="2970.94" cy="1147.46" r="5.88" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.88" opacity="0.9500" data-sp-name="m638" pointer-events="all"><title>FeurKing (feur25)
refactor(bindings): move seraplot-macros crate into bindings/macros
July 18, 2026 · +2/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="639" cx="2869.90" cy="1350.47" r="5.86" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.88" opacity="0.9500" data-sp-name="m639" pointer-events="all"><title>FeurKing (feur25)
fix(wasm): guard mimalloc global allocator behind cfg(not(target_arch = &quot;wasm32&quot;))
July 16, 2026 · +2/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="640" cx="2930.43" cy="1374.85" r="5.86" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.88" opacity="0.9500" data-sp-name="m640" pointer-events="all"><title>FeurKing (feur25)
refactor: move html/ into services/plot/html/
July 18, 2026 · +2/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="641" cx="2912.71" cy="1146.77" r="5.85" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.87" opacity="0.9500" data-sp-name="m641" pointer-events="all"><title>FeurKing (feur25)
fix(a11y): raise axis tick contrast to WCAG AA (2.54:1 -&gt; 4.83:1)
July 16, 2026 · +1/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="642" cx="2838.05" cy="1205.88" r="5.85" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.87" opacity="0.9500" data-sp-name="m642" pointer-events="all"><title>FeurKing (feur25)
fix(docs): stop the API panel from duplicating the page&#x27;s variant widget
July 17, 2026 · +1/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="643" cx="2834.93" cy="1307.20" r="5.85" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.87" opacity="0.9500" data-sp-name="m643" pointer-events="all"><title>FeurKing (feur25)
chore(docs): regenerate ml-registry.js with SeraDFrame/Table entries
July 17, 2026 · +1/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="644" cx="3027.36" cy="1179.99" r="5.85" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.87" opacity="0.9500" data-sp-name="m644" pointer-events="all"><title>FeurKing (feur25)
chore(docs): regenerate doc-registry.js with the 3 new variants
July 17, 2026 · +1/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="645" cx="2961.39" cy="1374.68" r="5.85" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.87" opacity="0.9500" data-sp-name="m645" pointer-events="all"><title>FeurKing (feur25)
chore(docs): regenerate doc-registry.js with the 4 new variants
July 17, 2026 · +1/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="646" cx="3045.74" cy="1206.58" r="5.76" fill="#f4b400" stroke="#ffffff" stroke-width="1.84" opacity="0.9500" data-sp-name="m646" pointer-events="all"><title>FeurKing (feur25)
feat: readme add content
July 19, 2026 · +0/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="647" cx="2937.63" cy="1600.37" r="19.19" fill="#2dd4bf" stroke="#ffffff" stroke-width="6.14" opacity="0.9500" data-sp-name="m647" pointer-events="all"><title>FeurKing (feur25)
fix(heatmap): polar variant missing its own chart_demo entry
July 25, 2026 · +49554/-7</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="648" cx="2978.85" cy="1600.37" r="19.16" fill="#ec4899" stroke="#ffffff" stroke-width="6.13" opacity="0.9500" data-sp-name="m648" pointer-events="all"><title>FeurKing (feur25)
refractor : delete seaborn_gallery.ipynb
July 25, 2026 · +0/-49309</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="649" cx="2958.27" cy="1626.63" r="11.33" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.62" opacity="0.9500" data-sp-name="m649" pointer-events="all"><title>FeurKing (feur25)
feat(powerbi): add SeraPlot custom visual (.pbiviz) for Power BI
July 20, 2026 · +8518/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="650" cx="2958.27" cy="1574.12" r="11.33" fill="#ec4899" stroke="#ffffff" stroke-width="3.62" opacity="0.9500" data-sp-name="m650" pointer-events="all"><title>FeurKing (feur25)
refractor: delete seraplot-powerbi directory
July 20, 2026 · +0/-8518</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="651" cx="2934.46" cy="1632.63" r="10.35" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.31" opacity="0.9500" data-sp-name="m651" pointer-events="all"><title>FeurKing (feur25)
feat(joint): rewrite as a true inventory/register dispatch, not a closed enum
July 22, 2026 · +4398/-1390</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="652" cx="2913.60" cy="1621.93" r="10.22" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.27" opacity="0.9500" data-sp-name="m652" pointer-events="all"><title>FeurKing (feur25)
fix(docs-gen): stop treating theme-only files as chart variants
July 22, 2026 · +5212/-252</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="653" cx="2905.80" cy="1600.45" r="9.76" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.12" opacity="0.9500" data-sp-name="m653" pointer-events="all"><title>FeurKing (feur25)
feat(area): add signed Wave variant for oscillating stackplot data
July 26, 2026 · +4371/-21</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="654" cx="2913.66" cy="1579.57" r="9.67" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.09" opacity="0.9500" data-sp-name="m654" pointer-events="all"><title>FeurKing (feur25)
fix(dendrogram,lollipop,wordcloud): chart_demo shape bugs, missing axis-hide classes, non-standard bg defaults
July 26, 2026 · +4139/-54</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="655" cx="2935.07" cy="1568.82" r="9.59" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.07" opacity="0.9500" data-sp-name="m655" pointer-events="all"><title>FeurKing (feur25)
build(wasm): redeploy with circular bar, population pyramid, lollipop custom, compact dendrogram
July 26, 2026 · +4022/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="656" cx="2916.10" cy="1557.57" r="9.59" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.07" opacity="0.9500" data-sp-name="m656" pointer-events="all"><title>FeurKing (feur25)
build(wasm): redeploy with circular-bar/pyramid registry fix and lollipop styling
July 26, 2026 · +4022/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="657" cx="2891.82" cy="1583.17" r="9.59" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.07" opacity="0.9500" data-sp-name="m657" pointer-events="all"><title>FeurKing (feur25)
build(wasm): redeploy with nightingale/glow/glass pie variants
July 26, 2026 · +4022/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="658" cx="2891.38" cy="1617.35" r="9.59" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.07" opacity="0.9500" data-sp-name="m658" pointer-events="all"><title>FeurKing (feur25)
build(wasm): redeploy with diverging bar, circular params, refreshed relative/stacked previews
July 26, 2026 · +4022/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="659" cx="2915.02" cy="1644.57" r="9.59" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.07" opacity="0.9500" data-sp-name="m659" pointer-events="all"><title>FeurKing (feur25)
build(wasm): redeploy with pie labeled= param and reworked themes
July 26, 2026 · +4022/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="660" cx="2949.39" cy="1552.04" r="9.59" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.07" opacity="0.9500" data-sp-name="m660" pointer-events="all"><title>FeurKing (feur25)
build(wasm): redeploy with Neon/Cosmic/Plotly themes and doc fixes
July 26, 2026 · +4022/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="661" cx="2950.31" cy="1649.05" r="9.59" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.07" opacity="0.9500" data-sp-name="m661" pointer-events="all"><title>FeurKing (feur25)
build(wasm): redeploy with dedicated stacked variant and reworked Cosmic theme
July 26, 2026 · +4022/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="662" cx="2981.48" cy="1631.88" r="9.59" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.07" opacity="0.9500" data-sp-name="m662" pointer-events="all"><title>FeurKing (feur25)
build(wasm): redeploy with correlogram shape/layout engine and hexbin mincnt/nested
July 26, 2026 · +4022/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="663" cx="2981.48" cy="1568.86" r="9.59" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.07" opacity="0.9500" data-sp-name="m663" pointer-events="all"><title>FeurKing (feur25)
build(wasm): redeploy with scatter dual_style/continuous_hue/facet and bubble split
July 26, 2026 · +4022/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="664" cx="2894.36" cy="1561.26" r="9.59" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.07" opacity="0.9500" data-sp-name="m664" pointer-events="all"><title>FeurKing (feur25)
build(wasm): redeploy with hexbin log_counts/weighted/dotted/marginals
July 26, 2026 · +4020/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="665" cx="2893.61" cy="1639.29" r="9.59" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.07" opacity="0.9500" data-sp-name="m665" pointer-events="all"><title>FeurKing (feur25)
build(wasm): redeploy with grid fix and scatter sized/wide_form variants
July 26, 2026 · +4020/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="666" cx="2931.02" cy="1659.74" r="9.59" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.07" opacity="0.9500" data-sp-name="m666" pointer-events="all"><title>FeurKing (feur25)
build(wasm): redeploy with chainable-method fixes
July 26, 2026 · +4020/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="667" cx="2877.67" cy="1600.08" r="9.59" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.07" opacity="0.9500" data-sp-name="m667" pointer-events="all"><title>FeurKing (feur25)
build(wasm): redeploy with area family, waterfall/icicle fixes
July 26, 2026 · +4020/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="668" cx="2930.42" cy="1540.80" r="9.59" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.07" opacity="0.9500" data-sp-name="m668" pointer-events="all"><title>FeurKing (feur25)
build(wasm): redeploy with funnel grouped, kde stack/fill
July 26, 2026 · +4020/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="669" cx="2971.27" cy="1549.31" r="9.59" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.07" opacity="0.9500" data-sp-name="m669" pointer-events="all"><title>FeurKing (feur25)
build(wasm): redeploy with grid/flip/priority/strip/ribbon fixes
July 26, 2026 · +4020/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="670" cx="2972.18" cy="1651.88" r="9.59" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.07" opacity="0.9500" data-sp-name="m670" pointer-events="all"><title>FeurKing (feur25)
build(wasm): redeploy with grid_x/grid_y orientation swap
July 26, 2026 · +4020/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="671" cx="3001.44" cy="1622.51" r="9.59" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.07" opacity="0.9500" data-sp-name="m671" pointer-events="all"><title>FeurKing (feur25)
fix(chart-methods): make grid_x()/grid_y() filtering actually authoritative
July 26, 2026 · +4020/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="672" cx="3001.43" cy="1578.24" r="9.58" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.07" opacity="0.9500" data-sp-name="m672" pointer-events="all"><title>FeurKing (feur25)
build(wasm): redeploy with kde levels, funnel compare, ridgeline priority, demo/preview fixes
July 26, 2026 · +4019/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="673" cx="2902.13" cy="1541.16" r="9.09" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.91" opacity="0.9500" data-sp-name="m673" pointer-events="all"><title>FeurKing (feur25)
feat(joint): add 5 bivariate variants, cover the rest of the seaborn joint gallery
July 22, 2026 · +2953/-94</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="674" cx="2875.17" cy="1570.14" r="8.67" fill="#ec4899" stroke="#ffffff" stroke-width="2.78" opacity="0.9500" data-sp-name="m674" pointer-events="all"><title>FeurKing (feur25)
fix(joint,facet): resolve preview/playground cropping and vertical-marginal rotation bug
July 22, 2026 · +103/-2231</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="675" cx="2874.69" cy="1630.13" r="8.55" fill="#ec4899" stroke="#ffffff" stroke-width="2.74" opacity="0.9500" data-sp-name="m675" pointer-events="all"><title>FeurKing (feur25)
refactor(docs): extract embedded CSS from markdown into docs/theme/css/
July 21, 2026 · +491/-1650</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="676" cx="2900.04" cy="1659.26" r="8.51" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.72" opacity="0.9500" data-sp-name="m676" pointer-events="all"><title>FeurKing (feur25)
fix: area/correlogram/pulse registration, joint+boxplot+scatter+wordcloud doc gaps
July 25, 2026 · +1946/-131</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="677" cx="2948.98" cy="1531.11" r="8.47" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.71" opacity="0.9500" data-sp-name="m677" pointer-events="all"><title>FeurKing (feur25)
docs(area): rewrite area.md pointing at its own family, not line&#x27;s
July 26, 2026 · +1973/-51</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="678" cx="2949.27" cy="1669.91" r="8.42" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.69" opacity="0.9500" data-sp-name="m678" pointer-events="all"><title>FeurKing (feur25)
fix(dendrogram): real hclust-style clustering, fix inverted vertical layout, split per-variant
July 25, 2026 · +1281/-662</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="679" cx="3009.13" cy="1597.59" r="8.37" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.68" opacity="0.9500" data-sp-name="m679" pointer-events="all"><title>FeurKing (feur25)
refactor(docs): reorganize docs/theme into js/wasm/images/css subdirs, move theme override into docs
July 21, 2026 · +1850/-19</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="680" cx="2991.93" cy="1550.96" r="8.26" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.64" opacity="0.9500" data-sp-name="m680" pointer-events="all"><title>FeurKing (feur25)
docs: generate previews for circular bar/pyramid/lollipop-custom, refresh changed ones
July 26, 2026 · +1703/-12</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="681" cx="2992.64" cy="1649.24" r="8.17" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.61" opacity="0.9500" data-sp-name="m681" pointer-events="all"><title>FeurKing (feur25)
docs(canvas): add RéciTAC network + mission-control dashboard composition examples
July 20, 2026 · +1580/-15</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="682" cx="2914.65" cy="1671.83" r="7.89" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.52" opacity="0.9500" data-sp-name="m682" pointer-events="all"><title>FeurKing (feur25)
feat(joint): decouple main-panel technique from marginal technique
July 22, 2026 · +837/-407</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="683" cx="2863.39" cy="1614.52" r="7.84" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.51" opacity="0.9500" data-sp-name="m683" pointer-events="all"><title>FeurKing (feur25)
docs: document scatter dual_style/continuous_hue/facet and bubble split, regenerate previews
July 26, 2026 · +1185/-5</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="684" cx="2863.46" cy="1585.58" r="7.83" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.51" opacity="0.9500" data-sp-name="m684" pointer-events="all"><title>FeurKing (feur25)
docs: document new correlogram/hexbin variants, regenerate previews
July 26, 2026 · +1165/-13</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="685" cx="2915.74" cy="1526.81" r="7.81" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.50" opacity="0.9500" data-sp-name="m685" pointer-events="all"><title>FeurKing (feur25)
docs(hexbin): document log_counts/weighted/dotted/marginals, add previews
July 26, 2026 · +1150/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="686" cx="2967.96" cy="1529.41" r="7.70" fill="#ec4899" stroke="#ffffff" stroke-width="2.47" opacity="0.9500" data-sp-name="m686" pointer-events="all"><title>FeurKing (feur25)
feat(area): restructure into a proper family with 6 native variants
July 26, 2026 · +502/-537</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="687" cx="2968.12" cy="1671.56" r="7.63" fill="#ec4899" stroke="#ffffff" stroke-width="2.44" opacity="0.9500" data-sp-name="m687" pointer-events="all"><title>FeurKing (feur25)
refractor : delete tools directory
July 22, 2026 · +0/-959</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="688" cx="2882.88" cy="1544.78" r="7.62" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.44" opacity="0.9500" data-sp-name="m688" pointer-events="all"><title>FeurKing (feur25)
docs: document kde levels, funnel compare, ridgeline priority; regen previews
July 26, 2026 · +894/-55</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="689" cx="2876.11" cy="1649.11" r="7.60" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.43" opacity="0.9500" data-sp-name="m689" pointer-events="all"><title>FeurKing (feur25)
feat(joint): add joint chart family (hexbin_marginal, heat_scatter, layered_bivariate)
July 21, 2026 · +917/-12</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="690" cx="2933.11" cy="1679.68" r="7.58" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.43" opacity="0.9500" data-sp-name="m690" pointer-events="all"><title>FeurKing (feur25)
fix(docs): add missing polar/contour variant previews, real grouped bivariate KDE
July 25, 2026 · +738/-172</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="691" cx="2933.02" cy="1520.94" r="7.56" fill="#ec4899" stroke="#ffffff" stroke-width="2.42" opacity="0.9500" data-sp-name="m691" pointer-events="all"><title>FeurKing (feur25)
refactor(pie): merge glow/glass variants into a labeled= param on the base engine
July 26, 2026 · +0/-895</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="692" cx="3008.52" cy="1559.53" r="7.53" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.41" opacity="0.9500" data-sp-name="m692" pointer-events="all"><title>FeurKing (feur25)
docs: document funnel grouped and kde stack/fill, add previews
July 26, 2026 · +863/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="693" cx="2985.79" cy="1666.46" r="7.49" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.40" opacity="0.9500" data-sp-name="m693" pointer-events="all"><title>FeurKing (feur25)
docs: generate previews for nightingale/glow/glass pie variants
July 26, 2026 · +819/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="694" cx="2985.34" cy="1533.71" r="7.32" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.34" opacity="0.9500" data-sp-name="m694" pointer-events="all"><title>FeurKing (feur25)
feat(kde): add a genuine bivariate KDE contour variant
July 25, 2026 · +502/-169</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="695" cx="3008.84" cy="1640.76" r="7.23" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.31" opacity="0.9500" data-sp-name="m695" pointer-events="all"><title>FeurKing (feur25)
docs(scatter): document sized and wide_form, add previews
July 26, 2026 · +592/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="696" cx="3018.84" cy="1613.31" r="7.22" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.31" opacity="0.9500" data-sp-name="m696" pointer-events="all"><title>FeurKing (feur25)
fix(chart-methods): make chainable Chart methods composition-aware
July 25, 2026 · +408/-180</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="697" cx="3020.48" cy="1583.07" r="7.19" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.30" opacity="0.9500" data-sp-name="m697" pointer-events="all"><title>FeurKing (feur25)
fix(docs): illegible ML doc components, sunburst zoomable missing from preview/playground
July 21, 2026 · +536/-25</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="698" cx="2853.06" cy="1600.02" r="7.08" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.27" opacity="0.9500" data-sp-name="m698" pointer-events="all"><title>FeurKing (feur25)
feat(pie): add nightingale/glow/glass variants, fix gridlines never being wired
July 26, 2026 · +479/-3</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="699" cx="2867.49" cy="1553.20" r="7.05" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.26" opacity="0.9500" data-sp-name="m699" pointer-events="all"><title>FeurKing (feur25)
fix(docs): compute true required params per variant, not the full gettable param list
July 20, 2026 · +426/-30</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="700" cx="2882.65" cy="1665.35" r="7.03" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.25" opacity="0.9500" data-sp-name="m700" pointer-events="all"><title>FeurKing (feur25)
feat(chart-methods): add title/x_label/y_label/width/height/palette/color_hex/gridlines/hover chainable methods
July 20, 2026 · +418/-24</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="701" cx="2856.65" cy="1569.24" r="7.00" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.24" opacity="0.9500" data-sp-name="m701" pointer-events="all"><title>FeurKing (feur25)
feat(scatter): add dual_style, continuous_hue, facet variants
July 26, 2026 · +413/-7</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="702" cx="2897.85" cy="1677.46" r="6.94" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.22" opacity="0.9500" data-sp-name="m702" pointer-events="all"><title>FeurKing (feur25)
feat(correlogram): shape/shape2/layout engine, ellipse/pie_square/circle_legend, drop sorted
July 26, 2026 · +272/-112</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="703" cx="2856.33" cy="1630.71" r="6.94" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.22" opacity="0.9500" data-sp-name="m703" pointer-events="all"><title>FeurKing (feur25)
feat(hexbin): add log_counts, weighted, dotted, marginals variants
July 26, 2026 · +380/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="704" cx="2898.65" cy="1522.59" r="6.92" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.21" opacity="0.9500" data-sp-name="m704" pointer-events="all"><title>FeurKing (feur25)
docs: document area ribbon and violin strip redesign, regen previews
July 26, 2026 · +356/-14</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="705" cx="2957.85" cy="1515.17" r="6.89" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.20" opacity="0.9500" data-sp-name="m705" pointer-events="all"><title>FeurKing (feur25)
feat(bar): add circular barplot family and population pyramid variant
July 26, 2026 · +347/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="706" cx="2958.12" cy="1685.77" r="6.87" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.20" opacity="0.9500" data-sp-name="m706" pointer-events="all"><title>FeurKing (feur25)
docs(canvas): rework mission-control dashboard as a real hub-and-spoke composition
July 20, 2026 · +220/-116</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="707" cx="3021.86" cy="1629.95" r="6.82" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.18" opacity="0.9500" data-sp-name="m707" pointer-events="all"><title>FeurKing (feur25)
fix(docs-gen): regenerate doc-registry.js/ml-registry.js at their real theme/js path
July 25, 2026 · +289/-17</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="708" cx="3027.15" cy="1598.59" r="6.80" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.18" opacity="0.9500" data-sp-name="m708" pointer-events="all"><title>FeurKing (feur25)
feat(scatter): add sized and wide_form variants
July 26, 2026 · +291/-8</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="709" cx="2918.57" cy="1688.93" r="6.78" fill="#ec4899" stroke="#ffffff" stroke-width="2.17" opacity="0.9500" data-sp-name="m709" pointer-events="all"><title>FeurKing (feur25)
docs: rename bar previews to variant-first naming, add circular_grouped/diverging
July 26, 2026 · +6/-279</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="710" cx="3007.62" cy="1542.41" r="6.73" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.15" opacity="0.9500" data-sp-name="m710" pointer-events="all"><title>FeurKing (feur25)
fix(charts): grid()/grid_x()/grid_y() had no effect without gridlines=True
July 26, 2026 · +141/-119</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="711" cx="3002.67" cy="1663.89" r="6.70" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.14" opacity="0.9500" data-sp-name="m711" pointer-events="all"><title>FeurKing (feur25)
fix(docs-gen): resolve Rust string escapes in extract_kwargs, fixing corrupted registry
July 25, 2026 · +203/-41</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="712" cx="2882.94" cy="1527.60" r="6.69" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.14" opacity="0.9500" data-sp-name="m712" pointer-events="all"><title>FeurKing (feur25)
docs: refresh ancient relative/stacked/grouped-stacked bar previews
July 26, 2026 · +188/-49</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="713" cx="2859.09" cy="1646.96" r="6.67" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.13" opacity="0.9500" data-sp-name="m713" pointer-events="all"><title>FeurKing (feur25)
feat(bubble): add split variant (categorical half-circle bubble matrix)
July 26, 2026 · +228/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="714" cx="2919.90" cy="1509.96" r="6.67" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.13" opacity="0.9500" data-sp-name="m714" pointer-events="all"><title>FeurKing (feur25)
feat(kde): add stack and fill variants (seaborn multiple= parity)
July 26, 2026 · +225/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="715" cx="3023.97" cy="1566.73" r="6.64" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.12" opacity="0.9500" data-sp-name="m715" pointer-events="all"><title>FeurKing (feur25)
feat(kde): add levels variant, native bivariate hue+fill demo
July 26, 2026 · +210/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="716" cx="2846.05" cy="1615.06" r="6.63" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.12" opacity="0.9500" data-sp-name="m716" pointer-events="all"><title>FeurKing (feur25)
feat(funnel): add compare variant for native multi-funnel comparison
July 26, 2026 · +207/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="717" cx="2846.16" cy="1584.96" r="6.60" fill="#ec4899" stroke="#ffffff" stroke-width="2.11" opacity="0.9500" data-sp-name="m717" pointer-events="all"><title>FeurKing (feur25)
fix(chart-methods): migrate 32 more chainable methods to the composition-aware injectors
July 25, 2026 · +34/-162</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="718" cx="2943.55" cy="1693.16" r="6.59" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.11" opacity="0.9500" data-sp-name="m718" pointer-events="all"><title>FeurKing (feur25)
fix(chart-methods): audit and repair broken chainable methods
July 26, 2026 · +98/-93</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="719" cx="2943.44" cy="1507.52" r="6.54" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.09" opacity="0.9500" data-sp-name="m719" pointer-events="all"><title>FeurKing (feur25)
feat(funnel): add grouped variant for shared-stage colored comparison
July 26, 2026 · +168/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="720" cx="2981.04" cy="1682.69" r="6.54" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.09" opacity="0.9500" data-sp-name="m720" pointer-events="all"><title>FeurKing (feur25)
feat(bar): add diverging variant (horizontal, values labeled inside bars)
July 26, 2026 · +160/-8</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="721" cx="2980.44" cy="1517.75" r="6.49" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.08" opacity="0.9500" data-sp-name="m721" pointer-events="all"><title>FeurKing (feur25)
fix(docs): stop cropping chart previews, retheme design tokens on Radix Colors
July 21, 2026 · +113/-35</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="722" cx="2867.90" cy="1536.79" r="6.48" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.07" opacity="0.9500" data-sp-name="m722" pointer-events="all"><title>FeurKing (feur25)
feat(hexbin): add mincnt and nested variants
July 26, 2026 · +141/-3</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="723" cx="2866.48" cy="1663.01" r="6.43" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.06" opacity="0.9500" data-sp-name="m723" pointer-events="all"><title>FeurKing (feur25)
docs: document pie labeled= param, add missing bar API sections
July 26, 2026 · +123/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="724" cx="3016.29" cy="1655.51" r="6.41" fill="#ec4899" stroke="#ffffff" stroke-width="2.05" opacity="0.9500" data-sp-name="m724" pointer-events="all"><title>FeurKing (feur25)
refractor : delete seaborn_gallery_catalog.md
July 22, 2026 · +0/-117</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="725" cx="3000.89" cy="1527.87" r="6.41" fill="#ec4899" stroke="#ffffff" stroke-width="2.05" opacity="0.9500" data-sp-name="m725" pointer-events="all"><title>FeurKing (feur25)
fix(wasm): rebuild WASM bundle so live docs pick up the new stackplot variants
July 21, 2026 · +18/-98</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="726" cx="2851.18" cy="1553.92" r="6.40" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.05" opacity="0.9500" data-sp-name="m726" pointer-events="all"><title>FeurKing (feur25)
fix(theme): stop themes from forcing a background, add Glow/Glass textures
July 26, 2026 · +59/-52</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="727" cx="3034.09" cy="1619.54" r="6.37" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.04" opacity="0.9500" data-sp-name="m727" pointer-events="all"><title>FeurKing (feur25)
feat: cache and multiple constructor
July 25, 2026 · +87/-14</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="728" cx="2882.23" cy="1681.59" r="6.34" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.03" opacity="0.9500" data-sp-name="m728" pointer-events="all"><title>FeurKing (feur25)
fix(docs-gen): recognize chart_config! macro&#x27;s injected base fields
July 21, 2026 · +84/-10</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="729" cx="2997.07" cy="1678.80" r="6.34" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.03" opacity="0.9500" data-sp-name="m729" pointer-events="all"><title>FeurKing (feur25)
feat(lollipop): add custom variant (diamond markers, dashed stems)
July 26, 2026 · +94/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="730" cx="3021.91" cy="1549.48" r="6.33" fill="#1e3a8a" stroke="#ffffff" stroke-width="2.03" opacity="0.9500" data-sp-name="m730" pointer-events="all"><title>FeurKing (feur25)
fix(icicle): color by top-level branch instead of root, richer demo
July 26, 2026 · +45/-45</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="731" cx="2903.04" cy="1692.75" r="6.33" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.03" opacity="0.9500" data-sp-name="m731" pointer-events="all"><title>FeurKing (feur25)
fix(dendrogram): compact variant now truncates instead of just shrinking padding
July 26, 2026 · +88/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="732" cx="2904.22" cy="1507.45" r="6.33" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.03" opacity="0.9500" data-sp-name="m732" pointer-events="all"><title>FeurKing (feur25)
feat(theme): rename Deluxe&#x27;s neon alias to retro, add real Neon/Cosmic/Plotly themes
July 26, 2026 · +86/-3</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="733" cx="3036.62" cy="1585.73" r="6.29" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.01" opacity="0.9500" data-sp-name="m733" pointer-events="all"><title>FeurKing (feur25)
fix(build): wasm-bindgen output never included the SeraplotWASM shim, automate it
July 21, 2026 · +76/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="734" cx="2971.25" cy="1694.97" r="6.29" fill="#ec4899" stroke="#ffffff" stroke-width="2.01" opacity="0.9500" data-sp-name="m734" pointer-events="all"><title>FeurKing (feur25)
refractor : delete v2 directory
July 21, 2026 · +0/-76</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="735" cx="3027.65" cy="1644.85" r="6.29" fill="#ec4899" stroke="#ffffff" stroke-width="2.01" opacity="0.9500" data-sp-name="m735" pointer-events="all"><title>FeurKing (feur25)
fix(chart-methods): flip() and ~30 annotation methods only worked on bar
July 26, 2026 · +35/-41</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="736" cx="2929.59" cy="1700.43" r="6.27" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.01" opacity="0.9500" data-sp-name="m736" pointer-events="all"><title>FeurKing (feur25)
feat(pie): wire labeled= kwarg through to the new floating_labels flag
July 26, 2026 · +63/-8</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="737" cx="2970.67" cy="1505.56" r="6.26" fill="#1e3a8a" stroke="#ffffff" stroke-width="2.00" opacity="0.9500" data-sp-name="m737" pointer-events="all"><title>FeurKing (feur25)
fix(theme): drop Plotly, rework Cosmic&#x27;s texture
July 26, 2026 · +34/-34</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="738" cx="2836.99" cy="1602.17" r="6.25" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.00" opacity="0.9500" data-sp-name="m738" pointer-events="all"><title>FeurKing (feur25)
feat(violin): redesign strip as a raincloud plot
July 26, 2026 · +50/-15</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="739" cx="2840.57" cy="1570.27" r="6.23" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.99" opacity="0.9500" data-sp-name="m739" pointer-events="all"><title>FeurKing (feur25)
refactor(bar): one file per circular-bar variant, rename pyramid to its real key
July 26, 2026 · +52/-8</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="740" cx="2840.33" cy="1629.71" r="6.22" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.99" opacity="0.9500" data-sp-name="m740" pointer-events="all"><title>FeurKing (feur25)
feat(bar): gate diverging&#x27;s value labels behind show_values
July 26, 2026 · +31/-26</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="741" cx="2886.46" cy="1512.22" r="6.21" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.99" opacity="0.9500" data-sp-name="m741" pointer-events="all"><title>FeurKing (feur25)
fix(charts): make basic-vs-variant demo differences actually visible
July 26, 2026 · +42/-13</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="742" cx="2930.69" cy="1498.51" r="6.19" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.98" opacity="0.9500" data-sp-name="m742" pointer-events="all"><title>FeurKing (feur25)
feat(docs): seaborn-style showcase grid — caption below plot, no chrome
July 21, 2026 · +36/-14</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="743" cx="2956.68" cy="1499.27" r="6.17" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.98" opacity="0.9500" data-sp-name="m743" pointer-events="all"><title>FeurKing (feur25)
fix(docs): inline math never rendered, ML card contrast, API panel scope leak, OG social embeds
July 20, 2026 · +38/-9</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="744" cx="2956.71" cy="1701.61" r="6.16" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.97" opacity="0.9500" data-sp-name="m744" pointer-events="all"><title>FeurKing (feur25)
feat(ridgeline): add priority parameter for z-order control
July 26, 2026 · +36/-8</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="745" cx="3041.21" cy="1605.88" r="6.15" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.97" opacity="0.9500" data-sp-name="m745" pointer-events="all"><title>FeurKing (feur25)
fix(docs): retheme --sp-* tokens on Radix Bronze instead of neutral Slate dark
July 21, 2026 · +21/-21</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="746" cx="2843.59" cy="1644.59" r="6.14" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.96" opacity="0.9500" data-sp-name="m746" pointer-events="all"><title>FeurKing (feur25)
feat(area): add ribbon variant (ggplot-style bold-outlined 100% stack)
July 26, 2026 · +36/-3</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="747" cx="2995.34" cy="1513.48" r="6.13" fill="#ec4899" stroke="#ffffff" stroke-width="1.96" opacity="0.9500" data-sp-name="m747" pointer-events="all"><title>FeurKing (feur25)
fix(ci): remove dead tools/ steps from the mdbook deploy workflow
July 22, 2026 · +0/-38</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="748" cx="2868.55" cy="1521.31" r="6.13" fill="#ec4899" stroke="#ffffff" stroke-width="1.96" opacity="0.9500" data-sp-name="m748" pointer-events="all"><title>FeurKing (feur25)
fix(lib): remove blank lines
July 22, 2026 · +0/-38</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="749" cx="2867.21" cy="1678.42" r="6.12" fill="#ec4899" stroke="#ffffff" stroke-width="1.96" opacity="0.9500" data-sp-name="m749" pointer-events="all"><title>FeurKing (feur25)
docs : replace configuration to seraplot chart methods sub section
July 20, 2026 · +15/-20</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="750" cx="2852.53" cy="1538.59" r="6.11" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.95" opacity="0.9500" data-sp-name="m750" pointer-events="all"><title>FeurKing (feur25)
feat(docs): add a real-example column to every parameter table, non-hardcoded
July 26, 2026 · +24/-9</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="751" cx="2851.31" cy="1660.50" r="6.07" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.94" opacity="0.9500" data-sp-name="m751" pointer-events="all"><title>FeurKing (feur25)
fix(ridgeline): priority field could silently empty the whole payload
July 26, 2026 · +25/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="752" cx="3039.01" cy="1570.71" r="6.04" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.93" opacity="0.9500" data-sp-name="m752" pointer-events="all"><title>FeurKing (feur25)
fix(chart-methods): deep-strip backgrounds inside joint/facet iframes
July 26, 2026 · +20/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="753" cx="3016.66" cy="1670.83" r="6.04" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.93" opacity="0.9500" data-sp-name="m753" pointer-events="all"><title>FeurKing (feur25)
feat(chart-methods): add hover_family, a generic lineage-highlight method
July 26, 2026 · +21/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="754" cx="3016.13" cy="1529.30" r="6.02" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.93" opacity="0.9500" data-sp-name="m754" pointer-events="all"><title>FeurKing (feur25)
fix(bar): give stacked its own file and demo, stop borrowing grouped&#x27;s
July 26, 2026 · +14/-4</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="755" cx="2913.54" cy="1703.76" r="6.00" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.92" opacity="0.9500" data-sp-name="m755" pointer-events="all"><title>FeurKing (feur25)
style : css md chart-methods set white color
July 20, 2026 · +8/-8</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="756" cx="3038.41" cy="1634.16" r="6.00" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.92" opacity="0.9500" data-sp-name="m756" pointer-events="all"><title>FeurKing (feur25)
fix(chart-methods): swap grid_x()/grid_y() orientation mapping
July 26, 2026 · +8/-8</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="757" cx="2831.04" cy="1588.27" r="5.99" fill="#ec4899" stroke="#ffffff" stroke-width="1.92" opacity="0.9500" data-sp-name="m757" pointer-events="all"><title>FeurKing (feur25)
docs: drop redundant hbar/grouped-bar/stacked-bar SUMMARY.md entries
July 20, 2026 · +6/-9</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="758" cx="2888.13" cy="1695.60" r="5.98" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.91" opacity="0.9500" data-sp-name="m758" pointer-events="all"><title>FeurKing (feur25)
fix(joint): register joint with plot_family! so its docs page stops showing Loading forever
July 25, 2026 · +12/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="759" cx="3035.47" cy="1556.27" r="5.95" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.90" opacity="0.9500" data-sp-name="m759" pointer-events="all"><title>FeurKing (feur25)
fix(docs): carry the inset/recessed look through every seam of the playground widget
July 20, 2026 · +5/-5</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="760" cx="2913.80" cy="1495.72" r="5.94" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.90" opacity="0.9500" data-sp-name="m760" pointer-events="all"><title>FeurKing (feur25)
fix(lollipop): office season badges as pills, circular rings get value labels
July 26, 2026 · +8/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="761" cx="2992.26" cy="1693.17" r="5.93" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.90" opacity="0.9500" data-sp-name="m761" pointer-events="all"><title>FeurKing (feur25)
fix(docs): sink the playground banner into the page instead of floating it
July 20, 2026 · +4/-4</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="762" cx="2830.63" cy="1615.82" r="5.93" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.90" opacity="0.9500" data-sp-name="m762" pointer-events="all"><title>FeurKing (feur25)
refactor(bar): fold circular_labeled/circular_grid into params of circular
July 26, 2026 · +4/-4</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="763" cx="2942.31" cy="1708.51" r="5.92" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.89" opacity="0.9500" data-sp-name="m763" pointer-events="all"><title>FeurKing (feur25)
fix(docs): playground stuck on &quot;Loading WASM&quot; forever, drop unsafe iframe sandbox combo
July 20, 2026 · +5/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="764" cx="2985.37" cy="1502.38" r="5.91" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.89" opacity="0.9500" data-sp-name="m764" pointer-events="all"><title>FeurKing (feur25)
stye(chat-methods): change white to black color &#x27;cm-param-ty&#x27; text
July 21, 2026 · +3/-3</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="765" cx="2943.91" cy="1491.48" r="5.91" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.89" opacity="0.9500" data-sp-name="m765" pointer-events="all"><title>FeurKing (feur25)
build: redeploy wasm (20260727l) with this round&#x27;s fixes
July 26, 2026 · +3/-3</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="766" cx="3030.94" cy="1659.56" r="5.91" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.89" opacity="0.9500" data-sp-name="m766" pointer-events="all"><title>FeurKing (feur25)
build: redeploy wasm (20260727m) with grid and diverging fixes
July 26, 2026 · +3/-3</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="767" cx="2836.14" cy="1555.94" r="5.89" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.89" opacity="0.9500" data-sp-name="m767" pointer-events="all"><title>FeurKing (feur25)
fix(bar): default vertical bar renderer never drew category gridlines
July 26, 2026 · +5/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="768" cx="3010.06" cy="1515.78" r="5.88" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.88" opacity="0.9500" data-sp-name="m768" pointer-events="all"><title>FeurKing (feur25)
fix(boxplot): category labels were being cut off after 14 characters
July 25, 2026 · +2/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="769" cx="2892.16" cy="1498.38" r="5.88" fill="#ec4899" stroke="#ffffff" stroke-width="1.88" opacity="0.9500" data-sp-name="m769" pointer-events="all"><title>FeurKing (feur25)
fix(playground): variant tab labels showed the first alias instead of the canonical key
July 26, 2026 · +1/-3</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="770" cx="3011.05" cy="1684.52" r="5.88" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.88" opacity="0.9500" data-sp-name="m770" pointer-events="all"><title>FeurKing (feur25)
fix(waterfall): make basic and stepped visually distinct
July 26, 2026 · +2/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="771" cx="3029.15" cy="1536.26" r="5.86" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.88" opacity="0.9500" data-sp-name="m771" pointer-events="all"><title>FeurKing (feur25)
fix(docs): API playground preview parser breaks on apostrophes in demo arrays
July 26, 2026 · +2/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="772" cx="3049.46" cy="1593.51" r="5.85" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.87" opacity="0.9500" data-sp-name="m772" pointer-events="all"><title>FeurKing (feur25)
style : redesign playground pattern
July 20, 2026 · +1/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="773" cx="3049.14" cy="1618.47" r="5.85" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.87" opacity="0.9500" data-sp-name="m773" pointer-events="all"><title>FeurKing (feur25)
fix(docs): round the playground widget&#x27;s corners, deepen the inset shadow
July 20, 2026 · +1/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="774" cx="2852.72" cy="1675.23" r="5.85" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.87" opacity="0.9500" data-sp-name="m774" pointer-events="all"><title>FeurKing (feur25)
fix(docs): playground&#x27;s generic parents fallback used null instead of &quot;&quot;
July 21, 2026 · +1/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="775" cx="2871.87" cy="1692.43" r="5.76" fill="#f4b400" stroke="#ffffff" stroke-width="1.84" opacity="0.9500" data-sp-name="m775" pointer-events="all"><title>FeurKing (feur25)
style : redesign playground pattern
July 20, 2026 · +0/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="776" cx="2600.36" cy="1599.15" r="10.49" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.36" opacity="0.9500" data-sp-name="m776" pointer-events="all"><title>FeurKing (feur25)
refactor(canvas): split 3055-line dashboard/mod.rs into 12 focused modules
July 27, 2026 · +3114/-3047</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="777" cx="2623.85" cy="1599.15" r="10.11" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.24" opacity="0.9500" data-sp-name="m777" pointer-events="all"><title>FeurKing (feur25)
fix(canvas): split RéciTAC hairball into per-discipline charts, fix fullscreen scale, stop dot/line desync
July 27, 2026 · +3171/-2040</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="778" cx="2612.48" cy="1619.13" r="10.00" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.20" opacity="0.9500" data-sp-name="m778" pointer-events="all"><title>FeurKing (feur25)
docs(canvas): add real .zoom(), hover_group leader lines, and a satellite-charts composition example
July 27, 2026 · +4665/-270</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="779" cx="2612.48" cy="1579.64" r="9.59" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.07" opacity="0.9500" data-sp-name="m779" pointer-events="all"><title>FeurKing (feur25)
build: redeploy wasm (20260727n) with this round&#x27;s fixes and variants
July 27, 2026 · +4021/-3</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="780" cx="2590.02" cy="1619.65" r="9.59" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.07" opacity="0.9500" data-sp-name="m780" pointer-events="all"><title>FeurKing (feur25)
build: redeploy wasm (20260727o) with dendrogram fix and 3 new fusions
July 27, 2026 · +4021/-3</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="781" cx="2577.52" cy="1601.48" r="9.59" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.07" opacity="0.9500" data-sp-name="m781" pointer-events="all"><title>FeurKing (feur25)
build: redeploy wasm (20260727p) with scatter rug, gauge sparkline, treemap trend
July 27, 2026 · +4021/-3</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="782" cx="2590.46" cy="1578.43" r="9.59" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.07" opacity="0.9500" data-sp-name="m782" pointer-events="all"><title>FeurKing (feur25)
build: redeploy wasm (20260727q) with reworked scatter rug and gauge sparkline
July 27, 2026 · +4020/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="783" cx="2568.60" cy="1581.32" r="9.59" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.07" opacity="0.9500" data-sp-name="m783" pointer-events="all"><title>FeurKing (feur25)
build: redeploy wasm (20260727r) with gauge base_style dispatch
July 27, 2026 · +4020/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="784" cx="2602.51" cy="1559.97" r="9.59" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.07" opacity="0.9500" data-sp-name="m784" pointer-events="all"><title>FeurKing (feur25)
build: redeploy wasm (20260727s) with the no_value() toggle
July 27, 2026 · +4020/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="785" cx="2568.04" cy="1621.40" r="9.59" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.07" opacity="0.9500" data-sp-name="m785" pointer-events="all"><title>FeurKing (feur25)
build: redeploy wasm (20260727t) with the pie proportional demo fix
July 27, 2026 · +4020/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="786" cx="2601.28" cy="1637.64" r="8.76" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.80" opacity="0.9500" data-sp-name="m786" pointer-events="all"><title>FeurKing (feur25)
feat(canvas): rework the mission-control dashboard into a much bigger, richer composition
July 28, 2026 · +2329/-140</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="787" cx="2633.02" cy="1580.17" r="8.08" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.59" opacity="0.9500" data-sp-name="m787" pointer-events="all"><title>FeurKing (feur25)
feat(canvas): make the RéciTAC hairball an actually dominant network
July 27, 2026 · +1064/-420</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="788" cx="2633.37" cy="1617.91" r="8.05" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.57" opacity="0.9500" data-sp-name="m788" pointer-events="all"><title>FeurKing (feur25)
feat(canvas): let wedge() join link() hover groups, add outer-ring interactivity to RéciTAC docs example
July 27, 2026 · +1217/-218</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="789" cx="2577.33" cy="1563.26" r="7.60" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.43" opacity="0.9500" data-sp-name="m789" pointer-events="all"><title>FeurKing (feur25)
feat(canvas): dim-the-rest hover, drop radar for histogram+barh panels, truly fullscreen expand
July 27, 2026 · +889/-41</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="790" cx="2557.76" cy="1598.17" r="7.57" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.42" opacity="0.9500" data-sp-name="m790" pointer-events="all"><title>FeurKing (feur25)
feat(canvas): drive RéciTAC&#x27;s hairball from a real sp.bubble() chart, not hand-drawn circles
July 27, 2026 · +586/-311</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="791" cx="2624.55" cy="1564.00" r="7.29" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.33" opacity="0.9500" data-sp-name="m791" pointer-events="all"><title>FeurKing (feur25)
feat(docs): expand/collapse button on canvas previews, radar data labels, bubble-panel satellite mini-charts
July 27, 2026 · +634/-7</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="792" cx="2582.58" cy="1637.71" r="7.07" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.26" opacity="0.9500" data-sp-name="m792" pointer-events="all"><title>FeurKing (feur25)
feat(line): add Band variant (confidence/forecast band fusion)
July 27, 2026 · +466/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="793" cx="2625.61" cy="1634.10" r="7.03" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.25" opacity="0.9500" data-sp-name="m793" pointer-events="all"><title>FeurKing (feur25)
feat(gauge): add Sparkline variant (trend history fusion)
July 27, 2026 · +407/-33</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="794" cx="2643.40" cy="1594.85" r="7.02" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.25" opacity="0.9500" data-sp-name="m794" pointer-events="all"><title>FeurKing (feur25)
feat(bar): add Distribution variant (bar + boxplot fusion)
July 27, 2026 · +437/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="795" cx="2649.71" cy="1610.54" r="7.00" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.24" opacity="0.9500" data-sp-name="m795" pointer-events="all"><title>FeurKing (feur25)
feat(radar): add Band variant (uncertainty/range radar fusion)
July 27, 2026 · +424/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="796" cx="2616.53" cy="1648.34" r="6.99" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.24" opacity="0.9500" data-sp-name="m796" pointer-events="all"><title>FeurKing (feur25)
feat(pie): add Waffle variant (the &quot;square pie&quot;)
July 27, 2026 · +415/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="797" cx="2550.12" cy="1613.84" r="6.99" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.24" opacity="0.9500" data-sp-name="m797" pointer-events="all"><title>FeurKing (feur25)
feat(candlestick): add Volume variant (candle + volume histogram fusion)
July 27, 2026 · +414/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="798" cx="2586.76" cy="1548.55" r="6.99" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.24" opacity="0.9500" data-sp-name="m798" pointer-events="all"><title>FeurKing (feur25)
feat(gauge): let sparkline pick any base gauge style via base_style
July 27, 2026 · +230/-183</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="799" cx="2549.23" cy="1582.99" r="6.97" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.23" opacity="0.9500" data-sp-name="m799" pointer-events="all"><title>FeurKing (feur25)
feat(waterfall): add Trend variant (running-total line fusion)
July 27, 2026 · +402/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="800" cx="2559.91" cy="1563.95" r="6.95" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.23" opacity="0.9500" data-sp-name="m800" pointer-events="all"><title>FeurKing (feur25)
feat(scatter): add Rug variant (marginal tick rug fusion)
July 27, 2026 · +390/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="801" cx="2617.95" cy="1548.24" r="6.92" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.21" opacity="0.9500" data-sp-name="m801" pointer-events="all"><title>FeurKing (feur25)
feat(treemap): add Trend variant (period-over-period change fusion)
July 27, 2026 · +369/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="802" cx="2641.52" cy="1564.55" r="6.82" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.18" opacity="0.9500" data-sp-name="m802" pointer-events="all"><title>FeurKing (feur25)
feat(docs): auto-extract theme presets table from THEME_* constants
July 27, 2026 · +192/-116</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="803" cx="2566.10" cy="1640.54" r="6.77" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.17" opacity="0.9500" data-sp-name="m803" pointer-events="all"><title>FeurKing (feur25)
feat(heatmap): draw a real dendrogram on the Cluster variant
July 27, 2026 · +257/-25</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="804" cx="2650.66" cy="1579.95" r="6.67" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.14" opacity="0.9500" data-sp-name="m804" pointer-events="all"><title>FeurKing (feur25)
perf: fix the real framework-wide bottleneck (JSON sanitizer), extend big-N handling to every chart family
July 28, 2026 · +151/-79</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="805" cx="2641.99" cy="1633.07" r="6.51" fill="#ec4899" stroke="#ffffff" stroke-width="2.08" opacity="0.9500" data-sp-name="m805" pointer-events="all"><title>FeurKing (feur25)
refactor(ffi): replace ~15 hand-wrapped chainable methods with one dispatcher
July 27, 2026 · +21/-133</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="806" cx="2590.42" cy="1652.09" r="6.44" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.06" opacity="0.9500" data-sp-name="m806" pointer-events="all"><title>FeurKing (feur25)
fix(gauge): redesign Sparkline into a proper dashboard panel
July 27, 2026 · +112/-14</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="807" cx="2551.30" cy="1630.04" r="6.38" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.04" opacity="0.9500" data-sp-name="m807" pointer-events="all"><title>FeurKing (feur25)
fix(line): fix the 2.7.5-&gt;2.8.0 large-N regression, inherit scatter&#x27;s canvas fallback for every line variant
July 28, 2026 · +61/-44</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="808" cx="2601.21" cy="1541.20" r="6.35" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.03" opacity="0.9500" data-sp-name="m808" pointer-events="all"><title>FeurKing (feur25)
docs(canvas): integrate real sp.bubble()/sp.radar() panels into the RéciTAC example instead of a boxed sp.bar()
July 27, 2026 · +58/-37</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="809" cx="2659.41" cy="1597.55" r="6.33" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.02" opacity="0.9500" data-sp-name="m809" pointer-events="all"><title>FeurKing (feur25)
ci: add cross-platform release workflow (Linux/macOS wheels + native libs)
July 27, 2026 · +88/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="810" cx="2633.93" cy="1550.48" r="6.29" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.01" opacity="0.9500" data-sp-name="m810" pointer-events="all"><title>FeurKing (feur25)
fix(pie): proportional demo was indistinguishable from basic
July 27, 2026 · +65/-12</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="811" cx="2632.68" cy="1648.66" r="6.28" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.01" opacity="0.9500" data-sp-name="m811" pointer-events="all"><title>FeurKing (feur25)
fix(heatmap): glue the cluster dendrogram to labels instead of floating
July 27, 2026 · +57/-18</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="812" cx="2541.21" cy="1600.40" r="6.26" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.00" opacity="0.9500" data-sp-name="m812" pointer-events="all"><title>FeurKing (feur25)
fix(packaging): separate PyPI description from the repo README, bump to 2.8.4
July 28, 2026 · +65/-3</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="813" cx="2570.66" cy="1547.92" r="6.25" fill="#1e3a8a" stroke="#ffffff" stroke-width="2.00" opacity="0.9500" data-sp-name="m813" pointer-events="all"><title>FeurKing (feur25)
feat(framework): tag every displayed value with a shared sp-val class
July 27, 2026 · +33/-33</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="814" cx="2604.39" cy="1658.89" r="6.21" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.99" opacity="0.9500" data-sp-name="m814" pointer-events="all"><title>FeurKing (feur25)
docs(canvas): sync EN/FR RéciTAC summary prose with the real-chart hairball technique
July 27, 2026 · +35/-21</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="815" cx="2575.00" cy="1653.63" r="6.18" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.98" opacity="0.9500" data-sp-name="m815" pointer-events="all"><title>FeurKing (feur25)
fix(scatter): make rug ticks actually visible
July 27, 2026 · +36/-12</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="816" cx="2655.52" cy="1625.46" r="6.13" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.96" opacity="0.9500" data-sp-name="m816" pointer-events="all"><title>FeurKing (feur25)
feat(python): add display/render/view/plot/preview aliases for Chart.show()
July 28, 2026 · +32/-6</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="817" cx="2544.45" cy="1567.78" r="6.10" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.95" opacity="0.9500" data-sp-name="m817" pointer-events="all"><title>FeurKing (feur25)
fix(bar): relative and grouped_stacked never wired hover data
July 27, 2026 · +26/-5</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="818" cx="2657.23" cy="1565.78" r="6.06" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.94" opacity="0.9500" data-sp-name="m818" pointer-events="all"><title>FeurKing (feur25)
feat(js): support bool, Vec&lt;u32&gt;, Vec&lt;String&gt;, Option&lt;Vec&lt;String&gt;&gt; chart-method params
July 27, 2026 · +25/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="819" cx="2665.61" cy="1611.48" r="6.05" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.94" opacity="0.9500" data-sp-name="m819" pointer-events="all"><title>FeurKing (feur25)
feat(chart-methods): add no_value(), an inter-plot value-hiding toggle
July 27, 2026 · +23/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="820" cx="2665.80" cy="1583.70" r="6.04" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.93" opacity="0.9500" data-sp-name="m820" pointer-events="all"><title>FeurKing (feur25)
fix(chart-methods): flip() was a true no-op on icicle (missing data-sp)
July 27, 2026 · +15/-7</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="821" cx="2625.02" cy="1661.78" r="6.03" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.93" opacity="0.9500" data-sp-name="m821" pointer-events="all"><title>FeurKing (feur25)
fix(canvas): grouped circle/rect/text elements never received hover events
July 27, 2026 · +15/-5</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="822" cx="2537.55" cy="1623.48" r="5.98" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.91" opacity="0.9500" data-sp-name="m822" pointer-events="all"><title>FeurKing (feur25)
fix(ffi): sera_call/_sera_call never resolved built-in chart aliases
July 27, 2026 · +9/-4</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="823" cx="2588.55" cy="1532.85" r="5.94" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.90" opacity="0.9500" data-sp-name="m823" pointer-events="all"><title>FeurKing (feur25)
fix(packaging): correct PyPI repository/homepage links
July 28, 2026 · +8/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="824" cx="2551.24" cy="1645.23" r="5.93" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.90" opacity="0.9500" data-sp-name="m824" pointer-events="all"><title>FeurKing (feur25)
fix(docs): cache-bust the canvas preview iframes
July 27, 2026 · +4/-4</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="825" cx="2555.65" cy="1548.79" r="5.91" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.89" opacity="0.9500" data-sp-name="m825" pointer-events="all"><title>FeurKing (feur25)
fix(ci): use rustls-tls to avoid missing system OpenSSL on Linux, pin Python 3.11 for macOS wheel build
July 27, 2026 · +5/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="826" cx="2534.06" cy="1587.18" r="5.89" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.89" opacity="0.9500" data-sp-name="m826" pointer-events="all"><title>FeurKing (feur25)
fix(docs): API panel variant tickets invisible on mobile
July 27, 2026 · +3/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="827" cx="2613.96" cy="1533.06" r="5.89" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.89" opacity="0.9500" data-sp-name="m827" pointer-events="all"><title>FeurKing (feur25)
fix(packaging): add missing readme field, bump to 2.8.3
July 28, 2026 · +3/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="828" cx="2647.65" cy="1647.25" r="5.88" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.88" opacity="0.9500" data-sp-name="m828" pointer-events="all"><title>FeurKing (feur25)
chore: bump version to 2.8.1
July 27, 2026 · +2/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="829" cx="2648.97" cy="1550.87" r="5.88" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.88" opacity="0.9500" data-sp-name="m829" pointer-events="all"><title>FeurKing (feur25)
fix(canvas): the fullscreen preview modal never actually reached fullscreen
July 28, 2026 · +2/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="830" cx="2591.94" cy="1667.21" r="5.88" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.88" opacity="0.9500" data-sp-name="m830" pointer-events="all"><title>FeurKing (feur25)
chore: bump version to 2.8.2
July 28, 2026 · +2/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="831" cx="2628.34" cy="1536.55" r="5.85" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.87" opacity="0.9500" data-sp-name="m831" pointer-events="all"><title>FeurKing (feur25)
fix(flip): keep icicle labels attached to their rects after transpose
July 27, 2026 · +1/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="832" cx="2560.41" cy="1656.66" r="5.85" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.87" opacity="0.9500" data-sp-name="m832" pointer-events="all"><title>FeurKing (feur25)
fix(char-tabs) : css remove black background
July 28, 2026 · +1/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="833" cx="1921.19" cy="1599.40" r="11.32" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.62" opacity="0.9500" data-sp-name="m833" pointer-events="all"><title>FeurKing (feur25)
fix(wasm): build the docs bundle with the no-modules target, not web
August 12, 2026 · +4353/-4151</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="834" cx="1946.67" cy="1599.40" r="11.27" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.61" opacity="0.9500" data-sp-name="m834" pointer-events="all"><title>FeurKing (feur25)
fix(wasm): rebuild with --target no-modules instead of --target web
August 10, 2026 · +4274/-4072</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="835" cx="1933.98" cy="1619.88" r="9.95" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.18" opacity="0.9500" data-sp-name="m835" pointer-events="all"><title>FeurKing (feur25)
feat(parallel): add lineage variant, a converging timeline flow chart
August 11, 2026 · +4748/-65</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="836" cx="1911.29" cy="1621.39" r="9.91" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.17" opacity="0.9500" data-sp-name="m836" pointer-events="all"><title>FeurKing (feur25)
feat(dendrogram): add genealogy variant, a radial spiral evolutionary tree
August 11, 2026 · +4695/-46</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="837" cx="1933.98" cy="1578.96" r="9.90" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.17" opacity="0.9500" data-sp-name="m837" pointer-events="all"><title>FeurKing (feur25)
feat(bubble): add radial_rows variant, a labeled circular timeline
August 12, 2026 · +4718/-3</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="838" cx="1911.38" cy="1577.42" r="9.87" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.16" opacity="0.9500" data-sp-name="m838" pointer-events="all"><title>FeurKing (feur25)
feat(parallel): add chronicle variant, a category-to-year event flow
August 11, 2026 · +4628/-3</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="839" cx="1897.50" cy="1603.45" r="9.83" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.15" opacity="0.9500" data-sp-name="m839" pointer-events="all"><title>FeurKing (feur25)
feat(bubble): rebuild radial_rows as a real connected half-circle grid
August 12, 2026 · +4273/-276</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="840" cx="1889.38" cy="1582.44" r="9.82" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.14" opacity="0.9500" data-sp-name="m840" pointer-events="all"><title>FeurKing (feur25)
feat(parallel): rebuild lineage on a grid-bending model, not synthetic strands
August 11, 2026 · +4294/-238</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="841" cx="1888.92" cy="1624.21" r="9.75" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.12" opacity="0.9500" data-sp-name="m841" pointer-events="all"><title>FeurKing (feur25)
chore(wasm): rebuild and redeploy the wasm module (2026-08-10)
August 10, 2026 · +4160/-223</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="842" cx="1923.96" cy="1558.78" r="9.75" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.12" opacity="0.9500" data-sp-name="m842" pointer-events="all"><title>FeurKing (feur25)
feat(bubble): rework burst variant into a size-driven radial convergence
August 11, 2026 · +4285/-87</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="843" cx="1923.89" cy="1640.00" r="9.68" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.10" opacity="0.9500" data-sp-name="m843" pointer-events="all"><title>FeurKing (feur25)
feat(parallel): derive lineage&#x27;s convergence shape from real activity data
August 11, 2026 · +4212/-17</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="844" cx="1956.40" cy="1577.65" r="9.68" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.10" opacity="0.9500" data-sp-name="m844" pointer-events="all"><title>FeurKing (feur25)
feat(dendrogram): make genealogy a continuous hue wheel with organic wedges
August 12, 2026 · +4206/-12</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="845" cx="1956.44" cy="1621.13" r="9.68" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.10" opacity="0.9500" data-sp-name="m845" pointer-events="all"><title>FeurKing (feur25)
fix(dendrogram): add the missing viewBox and enrich the genealogy look
August 11, 2026 · +4197/-15</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="846" cx="1875.41" cy="1599.91" r="9.67" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.09" opacity="0.9500" data-sp-name="m846" pointer-events="all"><title>FeurKing (feur25)
feat(parallel): add a fine year grid and per-era spine lines to lineage
August 11, 2026 · +4196/-8</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="847" cx="1896.04" cy="1561.11" r="9.64" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.09" opacity="0.9500" data-sp-name="m847" pointer-events="all"><title>FeurKing (feur25)
feat(parallel): anchor lineage convergence low and open the funnel upward
August 11, 2026 · +4133/-6</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="848" cx="1901.81" cy="1642.37" r="9.64" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.08" opacity="0.9500" data-sp-name="m848" pointer-events="all"><title>FeurKing (feur25)
chore(wasm): rebuild and redeploy the wasm module (milestone + indicators)
August 10, 2026 · +4129/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="849" cx="1946.07" cy="1640.75" r="9.64" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.08" opacity="0.9500" data-sp-name="m849" pointer-events="all"><title>FeurKing (feur25)
chore(wasm): rebuild and redeploy the wasm module (bubble burst)
August 10, 2026 · +4129/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="850" cx="1946.21" cy="1557.93" r="9.64" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.08" opacity="0.9500" data-sp-name="m850" pointer-events="all"><title>FeurKing (feur25)
chore(wasm): rebuild and redeploy the wasm module (burst background/viewBox fix)
August 10, 2026 · +4129/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="851" cx="1970.07" cy="1595.14" r="9.64" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.08" opacity="0.9500" data-sp-name="m851" pointer-events="all"><title>FeurKing (feur25)
chore(wasm): redeploy build 20260814b for the radial_flow fixes
August 14, 2026 · +4129/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="852" cx="1867.27" cy="1579.27" r="9.64" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.08" opacity="0.9500" data-sp-name="m852" pointer-events="all"><title>FeurKing (feur25)
chore(wasm): redeploy build 20260814c for the radial_flow reorientation
August 14, 2026 · +4129/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="853" cx="1908.48" cy="1542.77" r="9.64" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.08" opacity="0.9500" data-sp-name="m853" pointer-events="all"><title>FeurKing (feur25)
chore(wasm): redeploy build 20260814d for the radial_flow value/curve/spacing fixes
August 14, 2026 · +4129/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="854" cx="1866.97" cy="1620.43" r="9.64" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.08" opacity="0.9500" data-sp-name="m854" pointer-events="all"><title>FeurKing (feur25)
chore(wasm): redeploy build 20260815a for the radial_flow city-label and sub-section-divider fixes
August 15, 2026 · +4129/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="855" cx="1977.02" cy="1615.32" r="8.83" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.82" opacity="0.9500" data-sp-name="m855" pointer-events="all"><title>FeurKing (feur25)
docs(reference): regenerate registries, add SeraReport/Firehose/heatmap preview assets
August 10, 2026 · +2529/-53</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="856" cx="1914.68" cy="1658.69" r="8.27" fill="#ec4899" stroke="#ffffff" stroke-width="2.65" opacity="0.9500" data-sp-name="m856" pointer-events="all"><title>FeurKing (feur25)
fix(bar): drop dual_arc/radial_bars/radial_waves, replace with radial_flow
August 14, 2026 · +377/-1353</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="857" cx="1881.22" cy="1643.47" r="8.11" fill="#ec4899" stroke="#ffffff" stroke-width="2.59" opacity="0.9500" data-sp-name="m857" pointer-events="all"><title>FeurKing (feur25)
build(workspace): drop the in-tree macro crate and stale package init
August 10, 2026 · +0/-1515</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="858" cx="1934.44" cy="1657.76" r="8.10" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.59" opacity="0.9500" data-sp-name="m858" pointer-events="all"><title>FeurKing (feur25)
perf(canvas): generalize the big-N native canvas-fallback path via inventory registries
August 10, 2026 · +1417/-84</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="859" cx="1934.53" cy="1541.02" r="8.03" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.57" opacity="0.9500" data-sp-name="m859" pointer-events="all"><title>FeurKing (feur25)
docs(pulse-pricing): rewrite as a product page (EN+FR)
August 10, 2026 · +1422/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="860" cx="1875.69" cy="1560.74" r="7.84" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.51" opacity="0.9500" data-sp-name="m860" pointer-events="all"><title>FeurKing (feur25)
fix(bar): fuse the spiral&#x27;s bars into one continuous interconnected band
August 12, 2026 · +599/-586</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="861" cx="1966.19" cy="1638.87" r="7.69" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.46" opacity="0.9500" data-sp-name="m861" pointer-events="all"><title>FeurKing (feur25)
feat(bar): add radial_bars and radial_waves, the generic radial-bar technique
August 13, 2026 · +1020/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="862" cx="1966.17" cy="1560.07" r="7.56" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.42" opacity="0.9500" data-sp-name="m862" pointer-events="all"><title>FeurKing (feur25)
feat(bar): add spiral_grouped, a clustered-bar spiral, sharing spiral&#x27;s core
August 13, 2026 · +648/-240</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="863" cx="1976.42" cy="1576.14" r="7.51" fill="#ec4899" stroke="#ffffff" stroke-width="2.40" opacity="0.9500" data-sp-name="m863" pointer-events="all"><title>FeurKing (feur25)
feat(bar): drop spiral_grouped, replace with multicategory_arc
August 13, 2026 · +370/-474</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="864" cx="1855.81" cy="1595.68" r="7.50" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.40" opacity="0.9500" data-sp-name="m864" pointer-events="all"><title>FeurKing (feur25)
fix(bar): rebuild as dual_arc, faithful to the reference this time
August 13, 2026 · +492/-339</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="865" cx="1888.49" cy="1542.60" r="7.47" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.39" opacity="0.9500" data-sp-name="m865" pointer-events="all"><title>FeurKing (feur25)
fix(ci): track theme assets referenced by book.toml but never added to git
August 10, 2026 · +808/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="866" cx="1890.96" cy="1659.02" r="7.36" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.36" opacity="0.9500" data-sp-name="m866" pointer-events="all"><title>FeurKing (feur25)
feat(dendrogram): add bloom, a multi-cluster radial hub network
August 12, 2026 · +609/-97</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="867" cx="1952.65" cy="1659.45" r="7.31" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.34" opacity="0.9500" data-sp-name="m867" pointer-events="all"><title>FeurKing (feur25)
fix(bar): rebuild spiral_grouped as the compound dual-panel chart it&#x27;s meant to be
August 13, 2026 · +505/-156</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="868" cx="1989.06" cy="1600.66" r="7.26" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.32" opacity="0.9500" data-sp-name="m868" pointer-events="all"><title>FeurKing (feur25)
feat(bar): add a spiral growth chart, quantified on every axis
August 12, 2026 · +606/-12</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="869" cx="1959.79" cy="1543.57" r="7.25" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.32" opacity="0.9500" data-sp-name="m869" pointer-events="all"><title>FeurKing (feur25)
feat(bar): add radial_pyramid variant - mirrored radial bar comparison template
August 16, 2026 · +604/-4</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="870" cx="1983.09" cy="1633.26" r="7.24" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.32" opacity="0.9500" data-sp-name="m870" pointer-events="all"><title>FeurKing (feur25)
feat(bar): add hedgehog, a shared-origin flow fan with a split marginal
August 12, 2026 · +593/-6</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="871" cx="1863.37" cy="1639.84" r="7.22" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.31" opacity="0.9500" data-sp-name="m871" pointer-events="all"><title>FeurKing (feur25)
docs(candlestick): add milestone and indicators variant tabs, live previews
August 10, 2026 · +587/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="872" cx="1921.75" cy="1528.33" r="7.10" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.27" opacity="0.9500" data-sp-name="m872" pointer-events="all"><title>FeurKing (feur25)
feat(heatmap): add hex_grid, a hexagon-cell categorical matrix
August 12, 2026 · +489/-3</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="873" cx="1992.17" cy="1583.72" r="7.09" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.27" opacity="0.9500" data-sp-name="m873" pointer-events="all"><title>FeurKing (feur25)
feat(heatmap): circular cluster heatmap variant with a radial dendrogram
August 10, 2026 · +488/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="874" cx="1849.31" cy="1611.90" r="7.09" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.27" opacity="0.9500" data-sp-name="m874" pointer-events="all"><title>FeurKing (feur25)
feat(heatmap): add horizon, a folded-band deviation ridge per row
August 13, 2026 · +485/-3</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="875" cx="1857.96" cy="1562.04" r="7.06" fill="#ec4899" stroke="#ffffff" stroke-width="2.26" opacity="0.9500" data-sp-name="m875" pointer-events="all"><title>FeurKing (feur25)
fix(bar): rebuild dual_arc as one dataset shown two ways, not two metrics
August 13, 2026 · +167/-299</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="876" cx="1983.62" cy="1560.30" r="7.01" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.24" opacity="0.9500" data-sp-name="m876" pointer-events="all"><title>FeurKing (feur25)
chore(plot): register chart_demo_registry and wasm_export, gate pulse behind its feature
August 10, 2026 · +431/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="877" cx="1925.43" cy="1673.33" r="7.01" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.24" opacity="0.9500" data-sp-name="m877" pointer-events="all"><title>FeurKing (feur25)
feat(bar): overhaul the diverging bar variant (stacked mode, overlay line, error bars)
August 10, 2026 · +375/-55</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="878" cx="1948.91" cy="1530.40" r="6.96" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.23" opacity="0.9500" data-sp-name="m878" pointer-events="all"><title>FeurKing (feur25)
feat(lollipop): add duel variant - radial goal-timeline arcs (El Clasico demo)
August 15, 2026 · +395/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="879" cx="1969.36" cy="1656.01" r="6.87" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.20" opacity="0.9500" data-sp-name="m879" pointer-events="all"><title>FeurKing (feur25)
feat(bubble): add burst variant - radial before/after topic-cluster burst
August 10, 2026 · +337/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="880" cx="1871.37" cy="1543.76" r="6.80" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.18" opacity="0.9500" data-sp-name="m880" pointer-events="all"><title>FeurKing (feur25)
fix(build): repoint seraplot-macros at its sibling crate, restore python package
August 10, 2026 · +294/-3</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="881" cx="1902.33" cy="1671.69" r="6.78" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.17" opacity="0.9500" data-sp-name="m881" pointer-events="all"><title>FeurKing (feur25)
feat(lollipop/duel): auto-scale the angular axis from data min/max, 3 full-sweep goals in the demo
August 15, 2026 · +281/-6</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="882" cx="1848.01" cy="1580.41" r="6.77" fill="#ec4899" stroke="#ffffff" stroke-width="2.17" opacity="0.9500" data-sp-name="m882" pointer-events="all"><title>FeurKing (feur25)
redesign(radial_pyramid): shared horizontal axis, per-category anchors, radius=value, mirrored opposite-direction sweep
August 16, 2026 · +122/-158</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="883" cx="1896.65" cy="1527.56" r="6.76" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.16" opacity="0.9500" data-sp-name="m883" pointer-events="all"><title>FeurKing (feur25)
docs(reference): regenerate doc-registry, add burst preview asset
August 10, 2026 · +274/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="884" cx="1995.46" cy="1616.30" r="6.76" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.16" opacity="0.9500" data-sp-name="m884" pointer-events="all"><title>FeurKing (feur25)
refractor: remove telemetry repository
August 13, 2026 · +273/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="885" cx="1873.99" cy="1659.65" r="6.73" fill="#ec4899" stroke="#ffffff" stroke-width="2.16" opacity="0.9500" data-sp-name="m885" pointer-events="all"><title>FeurKing (feur25)
refactor(candlestick): extract shared candle-body and volume-pane rendering
August 10, 2026 · +121/-140</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="886" cx="1942.93" cy="1673.31" r="6.73" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.15" opacity="0.9500" data-sp-name="m886" pointer-events="all"><title>FeurKing (feur25)
feat(candlestick): add milestone and indicators variants
August 10, 2026 · +260/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="887" cx="1850.08" cy="1629.58" r="6.69" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.14" opacity="0.9500" data-sp-name="m887" pointer-events="all"><title>FeurKing (feur25)
feat(chart): Sera Firehose ring-buffered high-frequency chart rendering
August 10, 2026 · +236/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="888" cx="1976.51" cy="1545.32" r="6.68" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.14" opacity="0.9500" data-sp-name="m888" pointer-events="all"><title>FeurKing (feur25)
feat(radial_flow): rework design - for bar radiant
August 15, 2026 · +171/-63</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="889" cx="1936.13" cy="1519.96" r="6.66" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.13" opacity="0.9500" data-sp-name="m889" pointer-events="all"><title>FeurKing (feur25)
fix(radial_pyramid): two genuinely separate never-touching loops (infinity topology), spaced value labels
August 16, 2026 · +137/-86</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="890" cx="1984.56" cy="1649.94" r="6.62" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.12" opacity="0.9500" data-sp-name="m890" pointer-events="all"><title>FeurKing (feur25)
feat(chart): generic add_media() overlay for image/video/text on any chart
August 10, 2026 · +204/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="891" cx="1839.10" cy="1598.82" r="6.62" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.12" opacity="0.9500" data-sp-name="m891" pointer-events="all"><title>FeurKing (feur25)
redesign(radial_pyramid): true mirror reflection (not rotation) between shared-center circles, decorative axis band
August 16, 2026 · +124/-79</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="892" cx="1878.31" cy="1529.02" r="6.61" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.12" opacity="0.9500" data-sp-name="m892" pointer-events="all"><title>FeurKing (feur25)
feat(charts): x/y alias support and assorted family polish (area, bubble, line, scatter)
August 10, 2026 · +187/-13</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="893" cx="1909.30" cy="1517.38" r="6.60" fill="#ec4899" stroke="#ffffff" stroke-width="2.11" opacity="0.9500" data-sp-name="m893" pointer-events="all"><title>FeurKing (feur25)
fix(lollipop/duel): each goal is its own stem stopping at its minute, plain sized head
August 15, 2026 · +83/-110</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="894" cx="1998.01" cy="1568.26" r="6.55" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.10" opacity="0.9500" data-sp-name="m894" pointer-events="all"><title>FeurKing (feur25)
refactor(charts): promote colorscale_color to shared common, unify polar angle math
August 10, 2026 · +90/-82</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="895" cx="1886.56" cy="1675.16" r="6.48" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.07" opacity="0.9500" data-sp-name="m895" pointer-events="all"><title>FeurKing (feur25)
feat(charts): promote catmull_rom_path to shared common, add moving_average/local_maxima_indices/draw_point_callout
August 10, 2026 · +107/-35</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="896" cx="2004.49" cy="1594.58" r="6.45" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.06" opacity="0.9500" data-sp-name="m896" pointer-events="all"><title>FeurKing (feur25)
fix(bar/radial_pyramid): rotate to a vertical shared axis so the two fans truly diverge left/right from one start point
August 16, 2026 · +66/-65</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="897" cx="1964.24" cy="1671.36" r="6.43" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.06" opacity="0.9500" data-sp-name="m897" pointer-events="all"><title>FeurKing (feur25)
fix(docs): resolve required/params fields to their actual kwarg names
August 12, 2026 · +119/-3</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="898" cx="1964.96" cy="1527.86" r="6.41" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.05" opacity="0.9500" data-sp-name="m898" pointer-events="all"><title>FeurKing (feur25)
redesign(radial_pyramid): diagonal antipodal circles matching reference layout, single continuous pivot axis
August 16, 2026 · +68/-49</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="899" cx="1858.56" cy="1655.57" r="6.35" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.03" opacity="0.9500" data-sp-name="m899" pointer-events="all"><title>FeurKing (feur25)
fix(chart): carry &lt;head&gt; styles into to_svg(), extend no_hover() to canvas charts
August 10, 2026 · +93/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="900" cx="1912.92" cy="1683.67" r="6.33" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.03" opacity="0.9500" data-sp-name="m900" pointer-events="all"><title>FeurKing (feur25)
feat(bubble): scale radial_rows demo to a real 40x9 correlation grid
August 12, 2026 · +62/-27</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="901" cx="1855.56" cy="1545.99" r="6.29" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.01" opacity="0.9500" data-sp-name="m901" pointer-events="all"><title>FeurKing (feur25)
fix(lollipop/duel): white background, bigger lollipop heads as goal-count pie fills
August 15, 2026 · +62/-16</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="902" cx="1999.36" cy="1631.69" r="6.23" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.99" opacity="0.9500" data-sp-name="m902" pointer-events="all"><title>FeurKing (feur25)
feat(webapp): binary-capable push channel, synchronous bind, disconnect hook
August 10, 2026 · +42/-18</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="903" cx="1842.20" cy="1565.64" r="6.22" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.99" opacity="0.9500" data-sp-name="m903" pointer-events="all"><title>FeurKing (feur25)
feat(bubble): let radial_rows carry named axis labels instead of numbers
August 12, 2026 · +46/-12</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="904" cx="1847.22" cy="1645.09" r="6.21" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.99" opacity="0.9500" data-sp-name="m904" pointer-events="all"><title>FeurKing (feur25)
fix(plot): integrate country dots, per-firm flow curves, city bubbles in radial_flow
August 14, 2026 · +34/-22</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="905" cx="1836.46" cy="1621.68" r="6.18" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.98" opacity="0.9500" data-sp-name="m905" pointer-events="all"><title>FeurKing (feur25)
fix(plot): move value inside bars, stop flow curves crossing bars, tighten country column
August 14, 2026 · +33/-16</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="906" cx="1934.45" cy="1686.63" r="6.18" fill="#ec4899" stroke="#ffffff" stroke-width="1.98" opacity="0.9500" data-sp-name="m906" pointer-events="all"><title>FeurKing (feur25)
fix(bar/radial_pyramid): drop background track rings, open a real axis gap between the two fans
August 16, 2026 · +8/-41</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="907" cx="1992.19" cy="1546.70" r="6.18" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.98" opacity="0.9500" data-sp-name="m907" pointer-events="all"><title>FeurKing (feur25)
fix(charts): stop hiding SVG legends by default, add format_axis_label helper
August 10, 2026 · +47/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="908" cx="1923.45" cy="1510.70" r="6.16" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.97" opacity="0.9500" data-sp-name="m908" pointer-events="all"><title>FeurKing (feur25)
fix(radial_pyramid): steep mirrored orientation (red under blue), single-column age axis
August 16, 2026 · +24/-21</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="909" cx="2009.52" cy="1609.19" r="6.12" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.96" opacity="0.9500" data-sp-name="m909" pointer-events="all"><title>FeurKing (feur25)
fix(dendrogram): fit genealogy in its fixed-height preview frame
August 12, 2026 · +26/-10</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="910" cx="2008.51" cy="1579.69" r="6.09" fill="#ec4899" stroke="#ffffff" stroke-width="1.95" opacity="0.9500" data-sp-name="m910" pointer-events="all"><title>FeurKing (feur25)
fix(parallel): let adjacent lineage eras genuinely overlap and cross
August 11, 2026 · +10/-20</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="911" cx="1832.83" cy="1584.55" r="6.09" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.95" opacity="0.9500" data-sp-name="m911" pointer-events="all"><title>FeurKing (feur25)
fix(statistical): tag discrete axis labels with sp-xt/sp-yt across chart families
August 13, 2026 · +15/-15</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="912" cx="1982.15" cy="1665.34" r="6.08" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.95" opacity="0.9500" data-sp-name="m912" pointer-events="all"><title>FeurKing (feur25)
fix(lollipop/duel): sweep 3/4 of a circle (270deg) instead of a quarter
August 16, 2026 · +16/-13</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="913" cx="1950.80" cy="1514.60" r="6.07" fill="#ec4899" stroke="#ffffff" stroke-width="1.94" opacity="0.9500" data-sp-name="m913" pointer-events="all"><title>FeurKing (feur25)
fix(bubble): burst uses the shared svg_open, not a hand-rolled black canvas
August 10, 2026 · +12/-15</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="914" cx="1862.82" cy="1530.54" r="6.07" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.94" opacity="0.9500" data-sp-name="m914" pointer-events="all"><title>FeurKing (feur25)
feat(lollipop/duel): richer demo (76 fixtures, 163 goals), fix callout z-order
August 16, 2026 · +16/-11</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="915" cx="1897.02" cy="1686.47" r="6.04" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.93" opacity="0.9500" data-sp-name="m915" pointer-events="all"><title>FeurKing (feur25)
fix(plot): reorient radial_flow into an asymmetric spiral, hide value via sp-val
August 14, 2026 · +11/-11</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="916" cx="1954.83" cy="1683.45" r="6.02" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.93" opacity="0.9500" data-sp-name="m916" pointer-events="all"><title>FeurKing (feur25)
fix(heatmap): radial_cluster falls back to labels when col_labels is omitted
August 10, 2026 · +17/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="917" cx="1886.35" cy="1515.76" r="6.02" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.93" opacity="0.9500" data-sp-name="m917" pointer-events="all"><title>FeurKing (feur25)
fix(wasm): resolve the wasm binary path from the loading script&#x27;s own URL
August 10, 2026 · +18/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="918" cx="1871.20" cy="1675.02" r="6.01" fill="#ec4899" stroke="#ffffff" stroke-width="1.92" opacity="0.9500" data-sp-name="m918" pointer-events="all"><title>FeurKing (feur25)
fix(bubble): drop the unlabeled size-legend circles from the burst variant
August 11, 2026 · +2/-15</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="919" cx="1980.07" cy="1530.18" r="5.99" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.92" opacity="0.9500" data-sp-name="m919" pointer-events="all"><title>FeurKing (feur25)
docs(heatmap): add the missing radial_cluster tab to the method reference page
August 10, 2026 · +15/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="920" cx="1999.71" cy="1646.77" r="5.98" fill="#ec4899" stroke="#ffffff" stroke-width="1.91" opacity="0.9500" data-sp-name="m920" pointer-events="all"><title>FeurKing (feur25)
test(radial_flow): drop the scratch preview-regeneration test
August 15, 2026 · +0/-13</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="921" cx="1841.13" cy="1550.60" r="5.98" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.91" opacity="0.9500" data-sp-name="m921" pointer-events="all"><title>FeurKing (feur25)
fix(lollipop/duel): leaner demo dataset with emphasized full-sweep goal stems
August 15, 2026 · +9/-4</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="922" cx="1827.82" cy="1609.39" r="5.96" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.91" opacity="0.9500" data-sp-name="m922" pointer-events="all"><title>FeurKing (feur25)
fix(playground): stop Monaco choking on the huge generated demo arrays
August 13, 2026 · +7/-4</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="923" cx="1834.78" cy="1636.61" r="5.96" fill="#ec4899" stroke="#ffffff" stroke-width="1.91" opacity="0.9500" data-sp-name="m923" pointer-events="all"><title>FeurKing (feur25)
fix(bar): apply the missing mix-blend-mode:multiply on spiral_grouped&#x27;s overlay wedges
August 13, 2026 · +5/-6</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="924" cx="2012.21" cy="1623.88" r="5.93" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.90" opacity="0.9500" data-sp-name="m924" pointer-events="all"><title>FeurKing (feur25)
chore(data): add module field to FnDoc entries, wire SecureDFrame exports
August 10, 2026 · +8/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="925" cx="2004.94" cy="1554.56" r="5.92" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.89" opacity="0.9500" data-sp-name="m925" pointer-events="all"><title>FeurKing (feur25)
fix(playground): resolve family key from build_X-style page signatures
August 11, 2026 · +6/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="926" cx="1898.13" cy="1506.84" r="5.88" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.88" opacity="0.9500" data-sp-name="m926" pointer-events="all"><title>FeurKing (feur25)
fix(wasm): rebuild the browser bundle so the playground matches source
August 12, 2026 · +2/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="927" cx="1857.10" cy="1670.61" r="5.88" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.88" opacity="0.9500" data-sp-name="m927" pointer-events="all"><title>FeurKing (feur25)
chore(wasm): redeploy build 20260813e for multicategory_arc
August 13, 2026 · +2/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="928" cx="1922.37" cy="1695.43" r="5.88" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.88" opacity="0.9500" data-sp-name="m928" pointer-events="all"><title>FeurKing (feur25)
chore(wasm): redeploy build 20260813f for dual_arc
August 13, 2026 · +2/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="929" cx="1937.06" cy="1504.57" r="5.88" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.88" opacity="0.9500" data-sp-name="m929" pointer-events="all"><title>FeurKing (feur25)
chore(wasm): redeploy build 20260813g for the rewritten dual_arc
August 13, 2026 · +2/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="930" cx="1996.39" cy="1661.13" r="5.88" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.88" opacity="0.9500" data-sp-name="m930" pointer-events="all"><title>FeurKing (feur25)
chore(wasm): redeploy build 20260813h for radial_bars and radial_waves
August 14, 2026 · +2/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="931" cx="1965.51" cy="1512.70" r="5.88" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.88" opacity="0.9500" data-sp-name="m931" pointer-events="all"><title>FeurKing (feur25)
chore(wasm): redeploy build 20260814a for radial_flow
August 14, 2026 · +2/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="932" cx="1828.05" cy="1570.51" r="5.86" fill="#ec4899" stroke="#ffffff" stroke-width="1.88" opacity="0.9500" data-sp-name="m932" pointer-events="all"><title>FeurKing (feur25)
fix(playground): stop animating the widget border, fixes keystroke input lag
August 13, 2026 · +1/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="933" cx="1977.16" cy="1679.28" r="5.85" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.87" opacity="0.9500" data-sp-name="m933" pointer-events="all"><title>FeurKing (feur25)
chore(gitignore): exclude Sera Pulse and SecureDFrame source from tracking
August 10, 2026 · +2/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="934" cx="1868.79" cy="1517.00" r="5.85" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.87" opacity="0.9500" data-sp-name="m934" pointer-events="all"><title>FeurKing (feur25)
fix(ci): bump deploy mdBook to 0.5.2 so production hashes assets
August 13, 2026 · +1/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="935" cx="1577.90" cy="1598.63" r="9.65" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.09" opacity="0.9500" data-sp-name="m935" pointer-events="all"><title>FeurKing (feur25)
chore(wasm): rebuild live-preview WASM (no-modules target) to include every variant added this session
August 19, 2026 · +4150/-2</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="936" cx="1597.93" cy="1598.63" r="7.50" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.40" opacity="0.9500" data-sp-name="m936" pointer-events="all"><title>FeurKing (feur25)
feat(circos): new multi-track circular family (labels, cluster boundary, bar tracks, heatmap, co-occurrence chords)
August 17, 2026 · +828/-3</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="937" cx="1589.93" cy="1614.45" r="7.35" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.35" opacity="0.9500" data-sp-name="m937" pointer-events="all"><title>FeurKing (feur25)
feat(chord): add bipartite variant, grouped items on the left ring into a colored attribute ring on the right
August 17, 2026 · +669/-30</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="938" cx="1589.93" cy="1582.83" r="7.33" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.35" opacity="0.9500" data-sp-name="m938" pointer-events="all"><title>FeurKing (feur25)
feat(radar): add petal variant, dual-series flower plot with historical/projected year badges
August 17, 2026 · +676/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="939" cx="1572.70" cy="1617.77" r="7.31" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.34" opacity="0.9500" data-sp-name="m939" pointer-events="all"><title>FeurKing (feur25)
feat(sankey): add hourglass variant, braided food-to-nutrient flow into a radial arc
August 19, 2026 · +657/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="940" cx="1572.74" cy="1579.48" r="7.30" fill="#ec4899" stroke="#ffffff" stroke-width="2.34" opacity="0.9500" data-sp-name="m940" pointer-events="all"><title>FeurKing (feur25)
remove(radial_pyramid): abandon variant per user request, drop registration and preview asset
August 17, 2026 · +1/-651</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="941" cx="1559.60" cy="1606.21" r="7.29" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.33" opacity="0.9500" data-sp-name="m941" pointer-events="all"><title>FeurKing (feur25)
feat(hexbin): add density voronoi variant with dark bg, particle overlay, rank-based inferno coloring
August 18, 2026 · +640/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="942" cx="1558.03" cy="1588.85" r="7.26" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.32" opacity="0.9500" data-sp-name="m942" pointer-events="all"><title>FeurKing (feur25)
feat(hexbin): add neural mesh variant (stroke-only dense voronoi, gray-red-orange-yellow density ramp, particle-tracking streaks)
August 18, 2026 · +617/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="943" cx="1556.16" cy="1623.29" r="7.25" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.32" opacity="0.9500" data-sp-name="m943" pointer-events="all"><title>FeurKing (feur25)
feat(sankey): add matrix variant, dot-grid of records flowing into a handful of category nodes
August 19, 2026 · +607/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="944" cx="1584.13" cy="1566.62" r="7.00" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.24" opacity="0.9500" data-sp-name="m944" pointer-events="all"><title>FeurKing (feur25)
feat(sankey): add beacon variant, single-hub radial route wheel with a continuous duration colorscale
August 23, 2026 · +424/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="945" cx="1584.06" cy="1630.61" r="6.95" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.22" opacity="0.9500" data-sp-name="m945" pointer-events="all"><title>FeurKing (feur25)
feat(hexbin): add bloom variant, Gaussian density-field iso-contours banded into organic islands
August 23, 2026 · +390/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="946" cx="1607.03" cy="1583.91" r="6.93" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.22" opacity="0.9500" data-sp-name="m946" pointer-events="all"><title>FeurKing (feur25)
feat(heatmap): add moods variant, genre-grouped punchcard with per-column categorical color
August 23, 2026 · +376/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="947" cx="1606.99" cy="1613.29" r="6.86" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.20" opacity="0.9500" data-sp-name="m947" pointer-events="all"><title>FeurKing (feur25)
fix(sankey): beacon radius now encodes real departure hour, angle groups by destination
August 23, 2026 · +268/-66</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="948" cx="1544.29" cy="1598.81" r="6.83" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.19" opacity="0.9500" data-sp-name="m948" pointer-events="all"><title>FeurKing (feur25)
feat(circos): add four derived layers (avg age, plays/listener, rank, age composition ring)
August 17, 2026 · +234/-82</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="949" cx="1557.55" cy="1571.94" r="6.78" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.17" opacity="0.9500" data-sp-name="m949" pointer-events="all"><title>FeurKing (feur25)
docs(heatmap): add hand-maintained Moods tab (EN+FR) with live preview iframe
August 23, 2026 · +288/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="950" cx="1615.08" cy="1598.89" r="6.78" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.17" opacity="0.9500" data-sp-name="m950" pointer-events="all"><title>FeurKing (feur25)
docs(hexbin): add hand-maintained Bloom tab (EN+FR) with live preview iframe
August 23, 2026 · +287/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="951" cx="1600.54" cy="1628.51" r="6.78" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.17" opacity="0.9500" data-sp-name="m951" pointer-events="all"><title>FeurKing (feur25)
docs(sankey): add hand-maintained Beacon tab (EN+FR) with live preview iframe
August 23, 2026 · +287/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="952" cx="1600.64" cy="1568.63" r="6.75" fill="#ec4899" stroke="#ffffff" stroke-width="2.16" opacity="0.9500" data-sp-name="m952" pointer-events="all"><title>FeurKing (feur25)
refactor(hexbin): rebuild bloom on the shared Frame/svg_open_rescalable helpers
August 23, 2026 · +78/-190</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="953" cx="1568.14" cy="1635.14" r="6.72" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.15" opacity="0.9500" data-sp-name="m953" pointer-events="all"><title>FeurKing (feur25)
fix(circos): unify hover data-idx across all rings, add co-occurrence degree and age-spread whisker layers
August 18, 2026 · +218/-35</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="954" cx="1543.65" cy="1580.34" r="6.58" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.10" opacity="0.9500" data-sp-name="m954" pointer-events="all"><title>FeurKing (feur25)
redesign(chord-bipartite): full-circle tiling, radial item labels, tangential wrapped attribute labels inside wedges
August 17, 2026 · +122/-61</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="955" cx="1568.94" cy="1560.44" r="6.52" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.09" opacity="0.9500" data-sp-name="m955" pointer-events="all"><title>FeurKing (feur25)
docs(book): add Circos Plot page, wire Bipartite into chord.md and Petal into radar.md
August 18, 2026 · +160/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="956" cx="1541.87" cy="1614.83" r="6.48" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.07" opacity="0.9500" data-sp-name="m956" pointer-events="all"><title>FeurKing (feur25)
feat(hexbin): richer neural mesh - multi-frame jitter overlay, glow filter, 5-stop ramp, wider canvas
August 18, 2026 · +111/-33</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="957" cx="1623.24" cy="1585.01" r="6.44" fill="#1e3a8a" stroke="#ffffff" stroke-width="2.06" opacity="0.9500" data-sp-name="m957" pointer-events="all"><title>FeurKing (feur25)
refactor(hexbin): share voronoi_cell/clip_halfplane/polygon_area helpers via hexbin::common
August 18, 2026 · +63/-63</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="958" cx="1623.09" cy="1612.78" r="6.37" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.04" opacity="0.9500" data-sp-name="m958" pointer-events="all"><title>FeurKing (feur25)
polish(sankey): give beacon real depth — atmospheric glow, gradient hub orb, elevated pills
August 23, 2026 · +88/-13</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="959" cx="1594.20" cy="1643.19" r="6.33" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.03" opacity="0.9500" data-sp-name="m959" pointer-events="all"><title>FeurKing (feur25)
fix(hexbin): damp isolated far-from-core points so remote point pairs stop reading as false density hotspots
August 19, 2026 · +49/-40</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="960" cx="1616.41" cy="1570.82" r="6.29" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.01" opacity="0.9500" data-sp-name="m960" pointer-events="all"><title>FeurKing (feur25)
polish(hexbin): fix stray cross-frame lines in sparse cells, dual-layer glow, taller poster canvas, legend caption
August 18, 2026 · +56/-21</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="961" cx="1594.28" cy="1554.13" r="6.21" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.99" opacity="0.9500" data-sp-name="m961" pointer-events="all"><title>FeurKing (feur25)
docs: add missing hand-maintained tabs for voronoi, neural, hourglass, matrix variants
August 19, 2026 · +56/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="962" cx="1616.28" cy="1626.64" r="6.20" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.98" opacity="0.9500" data-sp-name="m962" pointer-events="all"><title>FeurKing (feur25)
fix(hexbin): quiet periphery to remove stray cross-frame lines, biased color curve, organic edge-safe demo silhouette
August 19, 2026 · +38/-14</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="963" cx="1531.28" cy="1589.80" r="6.11" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.96" opacity="0.9500" data-sp-name="m963" pointer-events="all"><title>FeurKing (feur25)
fix(hexbin,sankey): rebalance neural/hourglass/matrix canvas aspect ratios to match the framework&#x27;s landscape convention, fixing the params-panel live-preview scroll
August 20, 2026 · +17/-17</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="964" cx="1552.97" cy="1639.20" r="6.10" fill="#ec4899" stroke="#ffffff" stroke-width="1.95" opacity="0.9500" data-sp-name="m964" pointer-events="all"><title>FeurKing (feur25)
fix(hexbin): switch voronoi variant to standard white chart background
August 18, 2026 · +9/-23</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="965" cx="1579.23" cy="1646.20" r="6.06" fill="#ec4899" stroke="#ffffff" stroke-width="1.94" opacity="0.9500" data-sp-name="m965" pointer-events="all"><title>FeurKing (feur25)
style(sankey): drop the blur-glow filter from beacon&#x27;s hub and pills
August 23, 2026 · +1/-24</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="966" cx="1543.54" cy="1564.86" r="6.03" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.93" opacity="0.9500" data-sp-name="m966" pointer-events="all"><title>FeurKing (feur25)
fix(sankey): add missing viewBox to every sankey variant&#x27;s svg root, fixing playground auto-fit for all of them
August 20, 2026 · +16/-4</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="967" cx="1529.97" cy="1605.17" r="5.96" fill="#ec4899" stroke="#ffffff" stroke-width="1.91" opacity="0.9500" data-sp-name="m967" pointer-events="all"><title>FeurKing (feur25)
fix(radar-petal): use standard white background like every other variant
August 17, 2026 · +4/-7</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="968" cx="1541.32" cy="1630.03" r="5.85" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.87" opacity="0.9500" data-sp-name="m968" pointer-events="all"><title>FeurKing (feur25)
chore(wasm,docs): regenerate doc-registry and rebuild live-preview WASM to include bloom
August 23, 2026 · +1/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="969" cx="1579.95" cy="1549.90" r="5.85" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.87" opacity="0.9500" data-sp-name="m969" pointer-events="all"><title>FeurKing (feur25)
chore(wasm,docs): rebuild live-preview WASM and doc-registry for the bloom refactor
August 23, 2026 · +1/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="970" cx="1554.64" cy="1555.13" r="5.85" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.87" opacity="0.9500" data-sp-name="m970" pointer-events="all"><title>FeurKing (feur25)
chore(wasm,docs): regenerate doc-registry and rebuild live-preview WASM to include beacon
August 23, 2026 · +1/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="971" cx="1630.58" cy="1598.28" r="5.85" fill="#1e3a8a" stroke="#ffffff" stroke-width="1.87" opacity="0.9500" data-sp-name="m971" pointer-events="all"><title>FeurKing (feur25)
chore(wasm,docs): regenerate doc-registry and rebuild live-preview WASM to include moods
August 23, 2026 · +1/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="972" cx="1609.06" cy="1641.36" r="5.76" fill="#f4b400" stroke="#ffffff" stroke-width="1.84" opacity="0.9500" data-sp-name="m972" pointer-events="all"><title>FeurKing (feur25)
chore(wasm): rebuild live-preview WASM with the resized hourglass/matrix/neural canvases
August 20, 2026 · +0/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="973" cx="1609.04" cy="1555.74" r="5.76" fill="#f4b400" stroke="#ffffff" stroke-width="1.84" opacity="0.9500" data-sp-name="m973" pointer-events="all"><title>FeurKing (feur25)
chore(wasm): rebuild live-preview WASM for the beacon depth upgrade
August 23, 2026 · +0/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="974" cx="1565.08" cy="1650.19" r="5.76" fill="#f4b400" stroke="#ffffff" stroke-width="1.84" opacity="0.9500" data-sp-name="m974" pointer-events="all"><title>FeurKing (feur25)
chore(wasm): rebuild live-preview WASM for the beacon time-axis rework
August 23, 2026 · +0/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="975" cx="1529.33" cy="1575.18" r="5.76" fill="#f4b400" stroke="#ffffff" stroke-width="1.84" opacity="0.9500" data-sp-name="m975" pointer-events="all"><title>FeurKing (feur25)
chore(wasm): rebuild live-preview WASM for the beacon glow removal
August 23, 2026 · +0/-0</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="976" cx="1238.11" cy="1599.99" r="8.51" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.72" opacity="0.9500" data-sp-name="m976" pointer-events="all"><title>FeurKing (feur25)
feat(docs): weekly auto-generated interactive commit-history graph
August 24, 2026 · +2076/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="977" cx="1257.74" cy="1599.99" r="8.24" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.64" opacity="0.9500" data-sp-name="m977" pointer-events="all"><title>FeurKing (feur25)
style(commit-history): use native hide_grid/segment_bars/no_select on margin bars
August 24, 2026 · +1669/-25</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="978" cx="1248.18" cy="1615.99" r="7.52" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.41" opacity="0.9500" data-sp-name="m978" pointer-events="all"><title>FeurKing (feur25)
feat(circle_pack): add swarm variant — a chronological commit swarm, plots real git history via front-chain packing per month
August 24, 2026 · +849/-1</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="979" cx="1248.17" cy="1584.55" r="7.04" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.25" opacity="0.9500" data-sp-name="m979" pointer-events="all"><title>FeurKing (feur25)
feat(canvas): add frieze/timeline/chronology inter-plot layout; group_hover on polygon; simplify circle_pack::swarm to a pure grouped organic pack
August 24, 2026 · +317/-133</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="980" cx="1231.25" cy="1616.55" r="6.54" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.09" opacity="0.9500" data-sp-name="m980" pointer-events="all"><title>FeurKing (feur25)
feat(canvas): native circle/polygon tooltips via cv.tooltip(), reusing the shared HoverSlot/#sp-tip card and media support; fix hover JS to find the right svg layer on multi-svg pages like canvas
August 24, 2026 · +149/-20</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="981" cx="1220.91" cy="1604.56" r="6.41" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.05" opacity="0.9500" data-sp-name="m981" pointer-events="all"><title>FeurKing (feur25)
feat(docs): English commit-history graph, embed it directly in the README
August 24, 2026 · +59/-58</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="982" cx="1231.89" cy="1583.31" r="6.41" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.05" opacity="0.9500" data-sp-name="m982" pointer-events="all"><title>FeurKing (feur25)
feat(canvas): avatar/subtitle tooltip slots, graceful hover-group degrade, polygon hover-group fix
August 24, 2026 · +105/-11</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="983" cx="1217.49" cy="1589.33" r="6.32" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.02" opacity="0.9500" data-sp-name="m983" pointer-events="all"><title>FeurKing (feur25)
fix(chart-methods): segment_bars() detects horizontal bar orientation
August 24, 2026 · +49/-37</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="984" cx="1215.81" cy="1619.24" r="6.25" fill="#2dd4bf" stroke="#ffffff" stroke-width="2.00" opacity="0.9500" data-sp-name="m984" pointer-events="all"><title>FeurKing (feur25)
fix(chart-methods): segment_bars() must key off the value axis, not the category axis
August 24, 2026 · +33/-32</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="985" cx="1240.45" cy="1570.38" r="6.22" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.99" opacity="0.9500" data-sp-name="m985" pointer-events="all"><title>FeurKing (feur25)
feat(canvas): frieze/timeline/chronology draw a double ring, a glowing thicker connector with a real curved row-wrap hook, a label stem, and scale ring size to each cell&#x27;s own weight
August 24, 2026 · +42/-15</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="986" cx="1239.25" cy="1629.79" r="6.04" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.93" opacity="0.9500" data-sp-name="m986" pointer-events="all"><title>FeurKing (feur25)
fix(hover): specificity-safe avatar sizing, cap entrance-animation stagger
August 24, 2026 · +12/-10</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="987" cx="1264.10" cy="1584.07" r="6.02" fill="#ec4899" stroke="#ffffff" stroke-width="1.93" opacity="0.9500" data-sp-name="m987" pointer-events="all"><title>FeurKing (feur25)
fix(circle_pack): swarm never draws an enclosing frame ring around a group&#x27;s cluster
August 24, 2026 · +8/-10</title></circle>
<circle class="sp-anch" data-sp-grp="feur25" data-group="feur25" data-idx="988" cx="1264.51" cy="1615.64" r="5.93" fill="#2dd4bf" stroke="#ffffff" stroke-width="1.90" opacity="0.9500" data-sp-name="m988" pointer-events="all"><title>FeurKing (feur25)
perf(canvas): use compositor transform + single filter for hover-group enlarge
August 24, 2026 · +5/-3</title></circle>
<text x="70.40" y="200.00" font-size="11.00" fill="#94a3b8" opacity="1.0000" font-weight="700" text-anchor="start" font-family="sans-serif" letter-spacing="1.20">
<tspan x="70.40" dy="0.00">INSERTIONS PER WEEK</tspan></text>
<text x="3139.60" y="410.40" font-size="11.00" fill="#94a3b8" opacity="1.0000" font-weight="700" text-anchor="start" font-family="sans-serif" letter-spacing="1.20">
<tspan x="3139.60" dy="0.00">DELETIONS PER WEEK</tspan></text>
<text x="220.00" y="96.00" font-size="36.00" fill="#1e2430" opacity="1.0000" font-weight="800" text-anchor="start" font-family="sans-serif" letter-spacing="1.00">
<tspan x="220.00" dy="0.00">Commit History</tspan></text>
<text x="220.00" y="132.00" font-size="16.00" fill="#64748b" opacity="1.0000" font-weight="normal" text-anchor="start" font-family="sans-serif" letter-spacing="0.00">
<tspan x="220.00" dy="0.00">every real commit from Sera's repo, one circle at a time</tspan></text>
<text x="3638.00" y="96.00" font-size="16.00" fill="#94a3b8" opacity="1.0000" font-weight="700" text-anchor="end" font-family="sans-serif" letter-spacing="0.00">
<tspan x="3638.00" dy="0.00">2026-01-12 → 2026-08-24</tspan></text>
<text x="3638.00" y="132.00" font-size="15.00" fill="#64748b" opacity="1.0000" font-weight="normal" text-anchor="end" font-family="sans-serif" letter-spacing="0.00">
<tspan x="3638.00" dy="0.00">989 commits · 1,636,680 lines changed · 2 contributors</tspan></text>
<circle cx="229.00" cy="1790.00" r="8.00" fill="#2dd4bf" stroke="#ffffff" stroke-width="3.00" opacity="0.9500"/>
<text x="246.00" y="1795.00" font-size="13.00" fill="#64748b" opacity="1.0000" font-weight="normal" text-anchor="start" font-family="sans-serif" letter-spacing="0.00">
<tspan x="246.00" dy="0.00">Turquoise ring: more insertions than deletions</tspan></text>
<circle cx="229.00" cy="1817.00" r="8.00" fill="#ec4899" stroke="#ffffff" stroke-width="3.00" opacity="0.9500"/>
<text x="246.00" y="1822.00" font-size="13.00" fill="#64748b" opacity="1.0000" font-weight="normal" text-anchor="start" font-family="sans-serif" letter-spacing="0.00">
<tspan x="246.00" dy="0.00">Pink ring: more deletions than insertions</tspan></text>
<circle cx="229.00" cy="1844.00" r="8.00" fill="#1e3a8a" stroke="#ffffff" stroke-width="3.00" opacity="0.9500"/>
<text x="246.00" y="1849.00" font-size="13.00" fill="#64748b" opacity="1.0000" font-weight="normal" text-anchor="start" font-family="sans-serif" letter-spacing="0.00">
<tspan x="246.00" dy="0.00">Dark blue circle: as many insertions as deletions</tspan></text>
<circle cx="229.00" cy="1871.00" r="8.00" fill="#f4b400" stroke="#ffffff" stroke-width="3.00" opacity="0.9500"/>
<text x="246.00" y="1876.00" font-size="13.00" fill="#64748b" opacity="1.0000" font-weight="normal" text-anchor="start" font-family="sans-serif" letter-spacing="0.00">
<tspan x="246.00" dy="0.00">Small yellow circle: commit with no file changed</tspan></text>
<polygon points="229.00,1890.00 235.93,1894.00 235.93,1902.00 229.00,1906.00 222.07,1902.00 222.07,1894.00" fill="#94a3b8" stroke="#ffffff" stroke-width="2.60" opacity="1.0000"/>
<text x="246.00" y="1903.00" font-size="13.00" fill="#64748b" opacity="1.0000" font-weight="normal" text-anchor="start" font-family="sans-serif" letter-spacing="0.00">
<tspan x="246.00" dy="0.00">A hexagon is an automated commit</tspan></text>
<text x="220.00" y="1941.00" font-size="13.00" fill="#94a3b8" opacity="1.0000" font-weight="normal" text-anchor="start" font-family="sans-serif" letter-spacing="0.00">
<tspan x="220.00" dy="0.00">hover a commit for its details, or an author's mark to rescale the margins to their own activity</tspan></text>
<text x="3638.00" y="1980.00" font-size="13.00" fill="#94a3b8" opacity="1.0000" font-weight="normal" text-anchor="end" font-family="sans-serif" letter-spacing="0.00">
<tspan x="3638.00" dy="0.00">seraplot · regenerated automatically every week from Sera's git history</tspan></text>
</svg>
<!-- commit-history:end -->

The margins (insertions/deletions per week) and the rich hover cards only render in the full build; **<a href="https://feur25.github.io/Sera/commit-history.html" target="_blank" rel="noopener">open the live version →</a>** for those.