import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
import random

st.set_page_config(
    page_title="Algorithmic Trading Strategies Lab",
    page_icon="🤖",
    layout="wide"
)

def pct(x,d=2): return f"{round(x,d)}%"
def cr(x): return f"₹{x:,.2f}"

st.title("🤖 Algorithmic Trading Strategies Lab")
st.markdown("""
A hands-on introduction to **algorithmic and quantitative trading** — from basic
rule-based systems to backtesting, risk controls, and the realities of running
strategies on Indian markets (NSE/BSE).

Covered: ✅ Strategy types ✅ Backtesting engine ✅ Technical indicators
✅ Risk management ✅ Order types & execution ✅ Performance metrics
✅ Pitfalls (overfitting, slippage) ✅ Quiz & cheat sheet
""")

menu = st.sidebar.radio("Choose Module", [
    "Introduction to Algo Trading",
    "Types of Algo Strategies",
    "Moving Average Crossover",
    "Mean Reversion (Bollinger Bands)",
    "Momentum / Breakout Strategy",
    "Pairs Trading (Statistical Arbitrage)",
    "RSI Strategy",
    "MACD Strategy",
    "Backtesting Engine",
    "Performance Metrics",
    "Risk Management in Algo Trading",
    "Position Sizing",
    "Order Types & Execution",
    "Market Microstructure & Slippage",
    "Overfitting & Common Pitfalls",
    "High-Frequency Trading (HFT) Overview",
    "Algo Trading in India — Regulations",
    "Build Your Own Strategy",
    "Step-by-Step Solver",
    "Quiz Engine",
    "Formula Cheat Sheet",
    "Case Study — Nifty MA Crossover",
])

# ── Sample price data generator ──────────────────────────
@st.cache_data
def generate_price_series(n=252, start=22000, seed=42, trend=0.0003, vol=0.012):
    np.random.seed(seed)
    returns = np.random.normal(trend, vol, n)
    prices = [start]
    for r in returns:
        prices.append(prices[-1]*(1+r))
    dates = pd.date_range(end=pd.Timestamp.today(), periods=n+1, freq='B')
    return pd.DataFrame({"Date": dates, "Close": prices})

# =========================================================
if menu == "Introduction to Algo Trading":
    st.header("🤖 Introduction to Algorithmic Trading")
    st.markdown("""
## What is Algorithmic Trading?

**Algorithmic trading** (algo trading) uses computer programs to execute trades
based on **predefined rules** — price, time, volume, mathematical models —
without manual intervention.

## Why Algo Trading?

| Benefit | Explanation |
|---|---|
| **Speed** | Orders executed in milliseconds — humans can't compete |
| **Discipline** | No emotional decisions (fear, greed) |
| **Backtestable** | Test strategy on historical data BEFORE risking capital |
| **Scalability** | Run hundreds of strategies/instruments simultaneously |
| **Reduced costs** | Optimal order execution reduces market impact |

## The Algo Trading Workflow

1. **Idea Generation** — hypothesis about market inefficiency
2. **Strategy Design** — translate idea into precise rules
3. **Backtesting** — test on historical data
4. **Paper Trading** — test in real-time without real money
5. **Live Deployment** — execute with real capital (small size first)
6. **Monitoring & Refinement** — track performance, adjust

## Categories of Algo Strategies

| Category | Examples | Holding Period |
|---|---|---|
| **Trend Following** | Moving Average Crossover, Breakout | Days to months |
| **Mean Reversion** | Bollinger Bands, Pairs Trading | Hours to days |
| **Momentum** | RSI, MACD-based | Hours to weeks |
| **Arbitrage** | Statistical Arb, Index Arb | Seconds to hours |
| **Market Making** | Bid-ask spread capture | Seconds |
| **High-Frequency (HFT)** | Latency arbitrage | Microseconds |

## Indian Market Context

- **NSE/BSE** allow algo trading via approved APIs (broker-provided)
- **SEBI** requires algo strategies to be tagged and approved
- **Co-location** services available at NSE for low-latency access
- Popular platforms: **Zerodha Kite Connect, Upstox API, AngelOne SmartAPI, Interactive Brokers**
- **DMA (Direct Market Access)** required for institutional algo trading
""")
    col1, col2 = st.columns(2)
    col1.success("""
**Algo trading is NOT:**
- A guaranteed money-maker
- 'Set and forget' — needs continuous monitoring
- Only for HFT firms — retail algo trading is growing in India
""")
    col2.warning("""
**Prerequisites:**
- Programming (Python is most common)
- Statistics & probability
- Understanding of market microstructure
- Risk management discipline
- Access to historical + real-time data
""")

# =========================================================
elif menu == "Types of Algo Strategies":
    st.header("📊 Types of Algorithmic Trading Strategies")

    strategies = {
        "Trend Following": {
            "logic": "Buy when price is trending up, sell when trending down. 'The trend is your friend.'",
            "tools": "Moving averages, MACD, ADX, Donchian channels",
            "pros": "Works well in strong trending markets; simple to understand",
            "cons": "Whipsaws in range-bound markets; lag in entry/exit",
            "example": "Buy Nifty futures when 50-day MA crosses above 200-day MA (Golden Cross)"
        },
        "Mean Reversion": {
            "logic": "Prices tend to revert to their average over time. Buy oversold, sell overbought.",
            "tools": "Bollinger Bands, RSI, Z-score, Standard deviation bands",
            "pros": "Works well in range-bound markets; high win rate",
            "cons": "Dangerous in trending markets (catching a falling knife)",
            "example": "Buy when price touches lower Bollinger Band, sell when it touches upper band"
        },
        "Momentum": {
            "logic": "Stocks that have performed well recently continue to perform well (and vice versa).",
            "tools": "RSI, Rate of Change (ROC), relative strength ranking",
            "pros": "Captures strong moves; works across asset classes",
            "cons": "Momentum can reverse sharply (momentum crashes)",
            "example": "Buy top 10 Nifty 50 stocks by 3-month return; rebalance monthly"
        },
        "Statistical Arbitrage / Pairs Trading": {
            "logic": "Two historically correlated assets diverge temporarily — bet on convergence.",
            "tools": "Cointegration tests, Z-score of spread, correlation analysis",
            "pros": "Market-neutral (works in any market direction)",
            "cons": "Correlation can break down structurally; requires constant monitoring",
            "example": "HDFC Bank vs ICICI Bank — if spread widens beyond 2 std dev, short outperformer, long underperformer"
        },
        "Index / ETF Arbitrage": {
            "logic": "Exploit price differences between an index and its constituent basket, or ETF vs NAV.",
            "tools": "Real-time index value vs basket value calculation",
            "pros": "Low risk, market-neutral",
            "cons": "Requires very fast execution; high competition; thin margins",
            "example": "If Nifty futures trade at a large premium to fair value, sell futures + buy basket"
        },
        "Market Making": {
            "logic": "Continuously quote both buy and sell prices, profiting from the bid-ask spread.",
            "tools": "Order book analysis, inventory management models",
            "pros": "High frequency of small profits; provides liquidity",
            "cons": "Requires significant infrastructure; inventory risk",
            "example": "Quote Nifty option bid at ₹100.00 and ask at ₹100.50, capturing the ₹0.50 spread"
        },
    }

    for name, details in strategies.items():
        with st.expander(f"📌 {name}"):
            col1, col2 = st.columns(2)
            with col1:
                st.markdown(f"**Logic:** {details['logic']}")
                st.markdown(f"**Common Tools:** {details['tools']}")
            with col2:
                st.success(f"**Pros:** {details['pros']}")
                st.warning(f"**Cons:** {details['cons']}")
            st.info(f"**Example:** {details['example']}")

# =========================================================
elif menu == "Moving Average Crossover":
    st.header("📈 Moving Average Crossover Strategy")
    st.markdown("""
## The Classic Trend-Following Strategy

**Golden Cross:** Short-term MA crosses ABOVE long-term MA → BUY signal (bullish)
**Death Cross:** Short-term MA crosses BELOW long-term MA → SELL signal (bearish)

$$\\text{SMA}_n = \\frac{1}{n}\\sum_{i=0}^{n-1} P_{t-i}$$
""")

    col1, col2 = st.columns(2)
    with col1:
        short_window = st.slider("Short MA Window (days)", 5, 50, 20)
        long_window = st.slider("Long MA Window (days)", 50, 200, 50)
        seed = st.number_input("Random Seed (try different markets)", value=42, min_value=1)

    df = generate_price_series(seed=seed)
    df['SMA_short'] = df['Close'].rolling(short_window).mean()
    df['SMA_long'] = df['Close'].rolling(long_window).mean()
    df['Signal'] = 0
    df.loc[df['SMA_short'] > df['SMA_long'], 'Signal'] = 1
    df['Position'] = df['Signal'].diff()

    with col2:
        n_buy = (df['Position']==1).sum()
        n_sell = (df['Position']==-1).sum()
        st.metric("Buy Signals (Golden Cross)", n_buy)
        st.metric("Sell Signals (Death Cross)", n_sell)

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=df['Date'], y=df['Close'], name='Price', line=dict(color='gray', width=1)))
    fig.add_trace(go.Scatter(x=df['Date'], y=df['SMA_short'], name=f'SMA{short_window}', line=dict(color='#174EA6', width=2)))
    fig.add_trace(go.Scatter(x=df['Date'], y=df['SMA_long'], name=f'SMA{long_window}', line=dict(color='#C03B3B', width=2)))
    buys = df[df['Position']==1]
    sells = df[df['Position']==-1]
    fig.add_trace(go.Scatter(x=buys['Date'], y=buys['Close'], mode='markers', name='BUY',
                              marker=dict(symbol='triangle-up', size=12, color='green')))
    fig.add_trace(go.Scatter(x=sells['Date'], y=sells['Close'], mode='markers', name='SELL',
                              marker=dict(symbol='triangle-down', size=12, color='red')))
    fig.update_layout(title="MA Crossover Strategy on Simulated Nifty", height=450)
    st.plotly_chart(fig, use_container_width=True)

    # Simple backtest
    df['Returns'] = df['Close'].pct_change()
    df['Strategy_Returns'] = df['Signal'].shift(1) * df['Returns']
    cum_strategy = (1+df['Strategy_Returns'].fillna(0)).cumprod()
    cum_buyhold = (1+df['Returns'].fillna(0)).cumprod()

    col1, col2, col3 = st.columns(3)
    col1.metric("Strategy Return", pct((cum_strategy.iloc[-1]-1)*100))
    col2.metric("Buy & Hold Return", pct((cum_buyhold.iloc[-1]-1)*100))
    col3.metric("Outperformance", pct((cum_strategy.iloc[-1]-cum_buyhold.iloc[-1])*100))

    fig2 = go.Figure()
    fig2.add_trace(go.Scatter(x=df['Date'], y=cum_strategy, name='MA Strategy', line=dict(color='#157A42', width=2)))
    fig2.add_trace(go.Scatter(x=df['Date'], y=cum_buyhold, name='Buy & Hold', line=dict(color='gray', width=2, dash='dash')))
    fig2.update_layout(title="Cumulative Returns: Strategy vs Buy & Hold", height=350)
    st.plotly_chart(fig2, use_container_width=True)

    st.info("""
**Key Insight:** MA crossover works well in TRENDING markets but generates many
false signals (whipsaws) in RANGE-BOUND markets — each whipsaw costs you on
both the entry and exit. Try different seeds to see how performance varies!
""")

# =========================================================
elif menu == "Mean Reversion (Bollinger Bands)":
    st.header("📉 Mean Reversion — Bollinger Bands Strategy")
    st.markdown("""
## Bollinger Bands

$$\\text{Middle Band} = \\text{SMA}_n$$
$$\\text{Upper Band} = \\text{SMA}_n + k \\times \\sigma_n$$
$$\\text{Lower Band} = \\text{SMA}_n - k \\times \\sigma_n$$

**Strategy:** BUY when price touches/crosses LOWER band (oversold).
SELL when price touches/crosses UPPER band (overbought).
""")

    col1, col2 = st.columns(2)
    with col1:
        window = st.slider("Moving Average Window", 10, 50, 20)
        k = st.slider("Std Dev Multiplier (k)", 1.0, 3.0, 2.0, 0.5)
        seed_bb = st.number_input("Random Seed", value=7, min_value=1, key="bb_seed")

    df = generate_price_series(seed=seed_bb, trend=0.0, vol=0.012)
    df['SMA'] = df['Close'].rolling(window).mean()
    df['STD'] = df['Close'].rolling(window).std()
    df['Upper'] = df['SMA'] + k*df['STD']
    df['Lower'] = df['SMA'] - k*df['STD']
    df['Signal'] = 0
    df.loc[df['Close'] <= df['Lower'], 'Signal'] = 1   # buy
    df.loc[df['Close'] >= df['Upper'], 'Signal'] = -1  # sell

    with col2:
        n_buy_bb = (df['Signal']==1).sum()
        n_sell_bb = (df['Signal']==-1).sum()
        st.metric("Buy Signals (touch lower band)", n_buy_bb)
        st.metric("Sell Signals (touch upper band)", n_sell_bb)

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=df['Date'], y=df['Close'], name='Price', line=dict(color='black', width=1.5)))
    fig.add_trace(go.Scatter(x=df['Date'], y=df['Upper'], name='Upper Band', line=dict(color='#C03B3B', width=1, dash='dot')))
    fig.add_trace(go.Scatter(x=df['Date'], y=df['SMA'], name='Middle (SMA)', line=dict(color='gray', width=1)))
    fig.add_trace(go.Scatter(x=df['Date'], y=df['Lower'], name='Lower Band', line=dict(color='#157A42', width=1, dash='dot'),
                             fill='tonexty', fillcolor='rgba(2,180,172,0.05)'))
    buys = df[df['Signal']==1]; sells = df[df['Signal']==-1]
    fig.add_trace(go.Scatter(x=buys['Date'], y=buys['Close'], mode='markers', name='BUY',
                              marker=dict(symbol='triangle-up', size=10, color='green')))
    fig.add_trace(go.Scatter(x=sells['Date'], y=sells['Close'], mode='markers', name='SELL',
                              marker=dict(symbol='triangle-down', size=10, color='red')))
    fig.update_layout(title="Bollinger Bands Mean Reversion Strategy", height=450)
    st.plotly_chart(fig, use_container_width=True)

    st.warning("""
⚠️ **Mean Reversion Risk:** In a STRONG TREND, price can "ride the band" —
staying above the upper band (or below lower band) for extended periods.
Selling every "overbought" signal in a strong uptrend = catching a falling
knife in reverse. Always combine with a trend filter.
""")

# =========================================================
elif menu == "Momentum / Breakout Strategy":
    st.header("🚀 Momentum / Breakout Strategy")
    st.markdown("""
## Donchian Channel Breakout

$$\\text{Upper Channel} = \\max(\\text{High}_{t-n:t})$$
$$\\text{Lower Channel} = \\min(\\text{Low}_{t-n:t})$$

**Strategy:** BUY when price breaks ABOVE the n-day high (new momentum).
SELL/SHORT when price breaks BELOW the n-day low.

This is the core logic behind the famous **"Turtle Trading"** system.
""")

    col1, col2 = st.columns(2)
    with col1:
        n_period = st.slider("Breakout Lookback Period (days)", 10, 60, 20)
        seed_bo = st.number_input("Random Seed", value=21, min_value=1, key="bo_seed")

    df = generate_price_series(seed=seed_bo, trend=0.0005, vol=0.013)
    df['Upper_Channel'] = df['Close'].rolling(n_period).max()
    df['Lower_Channel'] = df['Close'].rolling(n_period).min()
    df['Signal'] = 0
    df.loc[df['Close'] >= df['Upper_Channel'].shift(1), 'Signal'] = 1
    df.loc[df['Close'] <= df['Lower_Channel'].shift(1), 'Signal'] = -1

    with col2:
        n_breakouts_up = (df['Signal']==1).sum()
        n_breakouts_dn = (df['Signal']==-1).sum()
        st.metric("Upside Breakouts", n_breakouts_up)
        st.metric("Downside Breakouts", n_breakouts_dn)

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=df['Date'], y=df['Close'], name='Price', line=dict(color='black', width=1.5)))
    fig.add_trace(go.Scatter(x=df['Date'], y=df['Upper_Channel'], name=f'{n_period}d High', line=dict(color='#157A42', width=1, dash='dot')))
    fig.add_trace(go.Scatter(x=df['Date'], y=df['Lower_Channel'], name=f'{n_period}d Low', line=dict(color='#C03B3B', width=1, dash='dot')))
    breaks_up = df[df['Signal']==1]; breaks_dn = df[df['Signal']==-1]
    fig.add_trace(go.Scatter(x=breaks_up['Date'], y=breaks_up['Close'], mode='markers', name='Breakout UP',
                              marker=dict(symbol='star', size=12, color='green')))
    fig.add_trace(go.Scatter(x=breaks_dn['Date'], y=breaks_dn['Close'], mode='markers', name='Breakout DOWN',
                              marker=dict(symbol='star', size=12, color='red')))
    fig.update_layout(title=f"Donchian Channel Breakout ({n_period}-day)", height=450)
    st.plotly_chart(fig, use_container_width=True)

    st.success("""
**Why breakouts work (sometimes):** A new n-day high suggests new information
or buying interest is pushing price into "discovery" territory — momentum can
follow through. **Why they fail:** False breakouts ("fakeouts") are common,
especially in choppy markets — price breaks out then immediately reverses.
""")

# =========================================================
elif menu == "Pairs Trading (Statistical Arbitrage)":
    st.header("🔗 Pairs Trading — Statistical Arbitrage")
    st.markdown("""
## The Concept

Find two stocks that historically move TOGETHER (cointegrated). When their
price relationship diverges significantly, bet on convergence:
- SHORT the outperformer
- LONG the underperformer

$$\\text{Spread} = P_A - \\beta \\times P_B$$
$$Z\\text{-score} = \\frac{\\text{Spread} - \\mu_{\\text{spread}}}{\\sigma_{\\text{spread}}}$$

**Entry:** |Z-score| > 2 (significant divergence)
**Exit:** Z-score reverts to 0 (mean)
""")

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**Example: HDFC Bank vs ICICI Bank**")
        beta_pairs = st.number_input("Hedge Ratio (β)", value=1.05)
        entry_z = st.number_input("Entry Z-score threshold", value=2.0)
        exit_z = st.number_input("Exit Z-score threshold", value=0.5)

    # Simulate two correlated series
    np.random.seed(15)
    n = 252
    common = np.random.normal(0.0003, 0.012, n)
    noise_a = np.random.normal(0, 0.005, n)
    noise_b = np.random.normal(0, 0.005, n)
    price_a = [1500]; price_b = [1100]
    for i in range(n):
        price_a.append(price_a[-1]*(1+common[i]+noise_a[i]))
        price_b.append(price_b[-1]*(1+common[i]*0.95+noise_b[i]))
    dates = pd.date_range(end=pd.Timestamp.today(), periods=n+1, freq='B')
    df_pairs = pd.DataFrame({"Date": dates, "Stock_A (HDFC)": price_a, "Stock_B (ICICI)": price_b})
    df_pairs['Spread'] = df_pairs['Stock_A (HDFC)'] - beta_pairs*df_pairs['Stock_B (ICICI)']
    df_pairs['Spread_Mean'] = df_pairs['Spread'].rolling(30).mean()
    df_pairs['Spread_STD'] = df_pairs['Spread'].rolling(30).std()
    df_pairs['Zscore'] = (df_pairs['Spread']-df_pairs['Spread_Mean'])/df_pairs['Spread_STD']

    with col2:
        n_long_signal = (df_pairs['Zscore'] < -entry_z).sum()
        n_short_signal = (df_pairs['Zscore'] > entry_z).sum()
        st.metric("Long A / Short B Signals", n_long_signal)
        st.metric("Short A / Long B Signals", n_short_signal)

    col1, col2 = st.columns(2)
    with col1:
        fig1 = go.Figure()
        fig1.add_trace(go.Scatter(x=df_pairs['Date'], y=df_pairs['Stock_A (HDFC)']/df_pairs['Stock_A (HDFC)'].iloc[0]*100,
                                  name='Stock A (normalised)', line=dict(color='#174EA6')))
        fig1.add_trace(go.Scatter(x=df_pairs['Date'], y=df_pairs['Stock_B (ICICI)']/df_pairs['Stock_B (ICICI)'].iloc[0]*100,
                                  name='Stock B (normalised)', line=dict(color='#C03B3B')))
        fig1.update_layout(title="Normalised Price Series (Base=100)", height=350)
        st.plotly_chart(fig1, use_container_width=True)
    with col2:
        fig2 = go.Figure()
        fig2.add_trace(go.Scatter(x=df_pairs['Date'], y=df_pairs['Zscore'], name='Z-score', line=dict(color='#6A0DAD')))
        fig2.add_hline(y=entry_z, line_dash='dash', line_color='red', annotation_text=f'+{entry_z} Short A/Long B')
        fig2.add_hline(y=-entry_z, line_dash='dash', line_color='green', annotation_text=f'-{entry_z} Long A/Short B')
        fig2.add_hline(y=0, line_color='gray')
        fig2.update_layout(title="Spread Z-score (Trading Signal)", height=350)
        st.plotly_chart(fig2, use_container_width=True)

    st.info("""
**Risk:** Pairs trading assumes the historical relationship between the two
stocks remains stable. **Structural breaks** (M&A, regulatory changes, sector
disruption) can permanently break the relationship — the spread may NEVER
revert. This is "cointegration risk."
""")

# =========================================================
elif menu == "RSI Strategy":
    st.header("📊 RSI (Relative Strength Index) Strategy")
    st.markdown("""
## RSI Formula

$$RSI = 100 - \\frac{100}{1+RS}$$
$$RS = \\frac{\\text{Average Gain over } n \\text{ periods}}{\\text{Average Loss over } n \\text{ periods}}$$

**Range:** 0 to 100

**Strategy:** RSI < 30 = Oversold (potential BUY). RSI > 70 = Overbought (potential SELL).
""")

    col1, col2 = st.columns(2)
    with col1:
        rsi_period = st.slider("RSI Period", 7, 21, 14)
        oversold = st.slider("Oversold Threshold", 15, 35, 30)
        overbought = st.slider("Overbought Threshold", 65, 85, 70)
        seed_rsi = st.number_input("Random Seed", value=33, min_value=1, key="rsi_seed")

    df = generate_price_series(seed=seed_rsi, trend=0.0, vol=0.014)
    delta = df['Close'].diff()
    gain = delta.where(delta>0, 0)
    loss = -delta.where(delta<0, 0)
    avg_gain = gain.rolling(rsi_period).mean()
    avg_loss = loss.rolling(rsi_period).mean()
    rs = avg_gain/avg_loss
    df['RSI'] = 100-(100/(1+rs))
    df['Signal'] = 0
    df.loc[df['RSI']<oversold, 'Signal'] = 1
    df.loc[df['RSI']>overbought, 'Signal'] = -1

    with col2:
        n_oversold = (df['RSI']<oversold).sum()
        n_overbought = (df['RSI']>overbought).sum()
        st.metric("Oversold Days (Buy zone)", n_oversold)
        st.metric("Overbought Days (Sell zone)", n_overbought)

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=df['Date'], y=df['Close'], name='Price', line=dict(color='black', width=1.5)))
    fig.update_layout(title="Price Chart", height=300)
    st.plotly_chart(fig, use_container_width=True)

    fig2 = go.Figure()
    fig2.add_trace(go.Scatter(x=df['Date'], y=df['RSI'], name='RSI', line=dict(color='#6A0DAD', width=2)))
    fig2.add_hline(y=overbought, line_dash='dash', line_color='red', annotation_text='Overbought')
    fig2.add_hline(y=oversold, line_dash='dash', line_color='green', annotation_text='Oversold')
    fig2.add_hline(y=50, line_color='gray')
    fig2.update_layout(title=f"RSI ({rsi_period}-period)", height=300, yaxis_range=[0,100])
    st.plotly_chart(fig2, use_container_width=True)

    st.warning("""
⚠️ **Divergence Trap:** RSI can stay "overbought" (>70) for extended periods
during strong uptrends — selling every overbought signal means missing the
biggest trends. Many traders combine RSI with trend filters (e.g., only take
RSI buy signals when price is above 200-day MA).
""")

# =========================================================
elif menu == "MACD Strategy":
    st.header("📈 MACD (Moving Average Convergence Divergence)")
    st.markdown("""
## MACD Formula

$$MACD = EMA_{12} - EMA_{26}$$
$$\\text{Signal Line} = EMA_9(MACD)$$
$$\\text{Histogram} = MACD - \\text{Signal Line}$$

**Strategy:** BUY when MACD crosses ABOVE signal line. SELL when MACD crosses BELOW.
""")

    col1, col2 = st.columns(2)
    with col1:
        fast = st.slider("Fast EMA", 5, 15, 12)
        slow = st.slider("Slow EMA", 20, 35, 26)
        signal_period = st.slider("Signal EMA", 5, 12, 9)
        seed_macd = st.number_input("Random Seed", value=55, min_value=1, key="macd_seed")

    df = generate_price_series(seed=seed_macd, trend=0.0002, vol=0.013)
    df['EMA_fast'] = df['Close'].ewm(span=fast, adjust=False).mean()
    df['EMA_slow'] = df['Close'].ewm(span=slow, adjust=False).mean()
    df['MACD'] = df['EMA_fast']-df['EMA_slow']
    df['Signal_Line'] = df['MACD'].ewm(span=signal_period, adjust=False).mean()
    df['Histogram'] = df['MACD']-df['Signal_Line']
    df['Cross'] = 0
    df.loc[(df['MACD']>df['Signal_Line'])&(df['MACD'].shift(1)<=df['Signal_Line'].shift(1)),'Cross']=1
    df.loc[(df['MACD']<df['Signal_Line'])&(df['MACD'].shift(1)>=df['Signal_Line'].shift(1)),'Cross']=-1

    with col2:
        n_macd_buy = (df['Cross']==1).sum()
        n_macd_sell = (df['Cross']==-1).sum()
        st.metric("MACD Buy Crossovers", n_macd_buy)
        st.metric("MACD Sell Crossovers", n_macd_sell)

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=df['Date'], y=df['Close'], name='Price', line=dict(color='black', width=1.5)))
    buys = df[df['Cross']==1]; sells = df[df['Cross']==-1]
    fig.add_trace(go.Scatter(x=buys['Date'], y=buys['Close'], mode='markers', name='BUY',
                              marker=dict(symbol='triangle-up', size=10, color='green')))
    fig.add_trace(go.Scatter(x=sells['Date'], y=sells['Close'], mode='markers', name='SELL',
                              marker=dict(symbol='triangle-down', size=10, color='red')))
    fig.update_layout(title="Price with MACD Signals", height=300)
    st.plotly_chart(fig, use_container_width=True)

    fig2 = go.Figure()
    fig2.add_trace(go.Scatter(x=df['Date'], y=df['MACD'], name='MACD', line=dict(color='#174EA6')))
    fig2.add_trace(go.Scatter(x=df['Date'], y=df['Signal_Line'], name='Signal Line', line=dict(color='#F5A623')))
    fig2.add_trace(go.Bar(x=df['Date'], y=df['Histogram'], name='Histogram',
                          marker_color=['#157A42' if h>0 else '#C03B3B' for h in df['Histogram'].fillna(0)]))
    fig2.add_hline(y=0, line_color='gray')
    fig2.update_layout(title="MACD Indicator", height=350)
    st.plotly_chart(fig2, use_container_width=True)

# =========================================================
elif menu == "Backtesting Engine":
    st.header("⚙️ Backtesting Engine")
    st.markdown("""
## What is Backtesting?

Testing a strategy on **historical data** to estimate how it would have performed.

## The Backtesting Process

1. Define entry/exit rules precisely
2. Apply rules to historical price data (avoid look-ahead bias!)
3. Calculate returns for each trade
4. Account for transaction costs and slippage
5. Compute performance metrics (Sharpe, drawdown, etc.)
6. Compare against benchmark (buy & hold)
""")

    col1, col2 = st.columns(2)
    with col1:
        strategy_type = st.selectbox("Strategy to Backtest", ["MA Crossover", "RSI Mean Reversion", "Buy & Hold"])
        seed_bt = st.number_input("Market Seed", value=100, min_value=1, key="bt_seed")
        initial_capital = st.number_input("Initial Capital (₹)", value=100000.0)
        txn_cost_bps = st.number_input("Transaction Cost (bps per trade)", value=5.0)

    df = generate_price_series(seed=seed_bt, n=500, trend=0.0002, vol=0.012)
    df['Returns'] = df['Close'].pct_change()

    if strategy_type == "MA Crossover":
        df['SMA20'] = df['Close'].rolling(20).mean()
        df['SMA50'] = df['Close'].rolling(50).mean()
        df['Signal'] = np.where(df['SMA20']>df['SMA50'], 1, 0)
    elif strategy_type == "RSI Mean Reversion":
        delta = df['Close'].diff()
        gain = delta.where(delta>0,0); loss=-delta.where(delta<0,0)
        rs = gain.rolling(14).mean()/loss.rolling(14).mean()
        df['RSI']=100-(100/(1+rs))
        df['Signal']=0
        df.loc[df['RSI']<30,'Signal']=1
        df.loc[df['RSI']>70,'Signal']=0
        df['Signal']=df['Signal'].replace(to_replace=0,method='ffill').fillna(0)
    else:
        df['Signal']=1

    df['Trade'] = df['Signal'].diff().abs().fillna(0)
    df['Strategy_Returns'] = df['Signal'].shift(1)*df['Returns'] - df['Trade']*(txn_cost_bps/10000)
    df['Strategy_Returns'] = df['Strategy_Returns'].fillna(0)
    df['Cum_Strategy'] = (1+df['Strategy_Returns']).cumprod()*initial_capital
    df['Cum_BuyHold'] = (1+df['Returns'].fillna(0)).cumprod()*initial_capital

    with col2:
        final_strategy = df['Cum_Strategy'].iloc[-1]
        final_bh = df['Cum_BuyHold'].iloc[-1]
        n_trades = int(df['Trade'].sum())
        st.metric("Final Strategy Value", cr(final_strategy))
        st.metric("Final Buy & Hold Value", cr(final_bh))
        st.metric("Number of Trades", n_trades)
        st.metric("Total Transaction Costs", cr(n_trades*initial_capital*txn_cost_bps/10000))

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=df['Date'], y=df['Cum_Strategy'], name='Strategy', line=dict(color='#157A42', width=2)))
    fig.add_trace(go.Scatter(x=df['Date'], y=df['Cum_BuyHold'], name='Buy & Hold', line=dict(color='gray', width=2, dash='dash')))
    fig.update_layout(title="Backtest: Strategy vs Buy & Hold", height=400, yaxis_title="Portfolio Value (₹)")
    st.plotly_chart(fig, use_container_width=True)

    # Drawdown chart
    cum_max = df['Cum_Strategy'].cummax()
    drawdown = (df['Cum_Strategy']-cum_max)/cum_max*100
    fig2 = go.Figure(go.Scatter(x=df['Date'], y=drawdown, fill='tozeroy',
                                line=dict(color='#C03B3B'), fillcolor='rgba(192,59,59,0.2)'))
    fig2.update_layout(title="Strategy Drawdown (%)", height=250, yaxis_title="Drawdown %")
    st.plotly_chart(fig2, use_container_width=True)
    st.metric("Maximum Drawdown", pct(drawdown.min()))

# =========================================================
elif menu == "Performance Metrics":
    st.header("📐 Algo Strategy Performance Metrics")
    st.markdown("""
## Key Performance Metrics

| Metric | Formula | Good Value |
|---|---|---|
| **CAGR** | (Ending/Beginning)^(1/years) - 1 | Higher is better |
| **Sharpe Ratio** | (Rp-Rf)/σp | > 1.0 good, > 2.0 excellent |
| **Sortino Ratio** | (Rp-Rf)/Downside σ | Higher than Sharpe is good |
| **Max Drawdown** | Largest peak-to-trough decline | < 20% preferred |
| **Calmar Ratio** | CAGR / |Max Drawdown| | > 1.0 good |
| **Win Rate** | Winning trades / Total trades | > 50% (but depends on R:R) |
| **Profit Factor** | Gross Profit / Gross Loss | > 1.5 good |
| **Average Win/Loss Ratio** | Avg Win / Avg Loss | Combined with win rate determines edge |
""")

    col1, col2 = st.columns(2)
    with col1:
        total_return = st.number_input("Total Return over period (%)", value=35.0)
        years = st.number_input("Years", value=2.0)
        annual_vol = st.number_input("Annualised Volatility (%)", value=18.0)
        rf = st.number_input("Risk-free Rate (%)", value=7.0)
        max_dd = st.number_input("Max Drawdown (%)", value=12.0)
        downside_vol = st.number_input("Downside Volatility (%)", value=10.0)
        n_trades_pm = st.number_input("Total Trades", value=120)
        win_rate_pm = st.number_input("Win Rate (%)", value=55.0)
        avg_win = st.number_input("Average Win (₹)", value=1500.0)
        avg_loss = st.number_input("Average Loss (₹)", value=900.0)

    cagr = ((1+total_return/100)**(1/years)-1)*100
    sharpe = (cagr-rf)/annual_vol
    sortino = (cagr-rf)/downside_vol
    calmar = cagr/max_dd
    n_wins = win_rate_pm/100*n_trades_pm
    n_losses = n_trades_pm-n_wins
    profit_factor = (n_wins*avg_win)/(n_losses*avg_loss) if n_losses>0 else float('inf')
    win_loss_ratio = avg_win/avg_loss

    with col2:
        metrics_df = pd.DataFrame({
            "Metric": ["CAGR","Sharpe Ratio","Sortino Ratio","Calmar Ratio",
                       "Win Rate","Profit Factor","Win/Loss Ratio","Expectancy per trade"],
            "Value": [pct(cagr), round(sharpe,2), round(sortino,2), round(calmar,2),
                      pct(win_rate_pm), round(profit_factor,2), round(win_loss_ratio,2),
                      cr(win_rate_pm/100*avg_win - (1-win_rate_pm/100)*avg_loss)],
            "Interpretation": [
                "Annualised compound return",
                "✅ Good" if sharpe>1 else ("⚠️ Moderate" if sharpe>0.5 else "❌ Poor"),
                "✅ Good" if sortino>1.5 else "⚠️ Moderate",
                "✅ Good" if calmar>1 else "⚠️ Moderate",
                "✅ Above 50%" if win_rate_pm>50 else "⚠️ Below 50% (need high R:R)",
                "✅ Profitable" if profit_factor>1.5 else ("⚠️ Marginal" if profit_factor>1 else "❌ Losing"),
                "Reward per ₹1 risked",
                "Expected ₹ per trade (must be positive!)"
            ]
        })
        st.dataframe(metrics_df, use_container_width=True)

    st.subheader("Expectancy Visualisation")
    expectancy = win_rate_pm/100*avg_win - (1-win_rate_pm/100)*avg_loss
    if expectancy > 0:
        st.success(f"✅ Positive expectancy: ₹{expectancy:.2f} per trade. Over {n_trades_pm} trades, expected total = ₹{expectancy*n_trades_pm:,.2f}")
    else:
        st.error(f"❌ Negative expectancy: ₹{expectancy:.2f} per trade. Strategy is a LOSING strategy over time!")

    st.info("""
**Key Insight:** A strategy with only 40% win rate can be PROFITABLE if
Win/Loss ratio is high enough (e.g., wins are 3x bigger than losses).
Conversely, a 70% win rate strategy can LOSE money if losses are much
bigger than wins. **Expectancy** is what matters, not win rate alone.
""")

# =========================================================
elif menu == "Risk Management in Algo Trading":
    st.header("🛡️ Risk Management in Algorithmic Trading")
    st.markdown("""
## Why Risk Management is CRITICAL in Algo Trading

A profitable strategy can still BLOW UP an account without proper risk controls.
Algo trading AMPLIFIES both gains AND losses due to speed and scale.

## Essential Risk Controls

| Control | Purpose | Typical Setting |
|---|---|---|
| **Position Sizing** | Limit exposure per trade | 1-2% of capital risk per trade |
| **Stop Loss** | Cap loss on each trade | Based on volatility (ATR multiples) |
| **Max Drawdown Limit** | Stop trading if losses exceed threshold | 10-20% of capital |
| **Daily Loss Limit** | Circuit breaker for the day | 2-5% of capital |
| **Max Open Positions** | Limit concentration risk | Diversify across 5-10 positions |
| **Correlation Limits** | Avoid concentrated directional bets | Max correlation between positions |
| **Kill Switch** | Emergency stop for system errors | Manual override always available |
""")

    col1, col2 = st.columns(2)
    with col1:
        capital_rm = st.number_input("Trading Capital (₹)", value=1000000.0)
        risk_per_trade = st.number_input("Risk per Trade (%)", value=1.0)
        stop_loss_pct = st.number_input("Stop Loss Distance (%)", value=2.0)
        atr = st.number_input("ATR (Average True Range, ₹)", value=200.0)
        atr_multiple = st.number_input("Stop = ATR × multiple", value=2.0)

    risk_amount = capital_rm * risk_per_trade/100
    position_size_pct = risk_amount/(stop_loss_pct/100)
    stop_distance_atr = atr*atr_multiple
    max_shares_atr = risk_amount/stop_distance_atr

    with col2:
        st.metric("Risk Amount per Trade", cr(risk_amount))
        st.metric("Position Size (by % stop)", cr(position_size_pct))
        st.metric("Stop Distance (ATR-based)", cr(stop_distance_atr))
        st.metric("Max Position Size (units, ATR-based)", f"{max_shares_atr:.0f} units")

    st.subheader("📉 Drawdown Scenario Simulator")
    consecutive_losses = st.slider("Consecutive Losing Trades", 1, 20, 5)
    capital_after = capital_rm * (1-risk_per_trade/100)**consecutive_losses
    pct_lost = (capital_rm-capital_after)/capital_rm*100
    st.metric(f"Capital after {consecutive_losses} consecutive losses",
              cr(capital_after), f"-{pct_lost:.2f}%")

    if pct_lost > 20:
        st.error(f"⚠️ {consecutive_losses} consecutive losses at {risk_per_trade}% risk = {pct_lost:.1f}% drawdown. Most strategies have losing streaks of 5-10 trades!")
    else:
        st.success(f"✅ Even {consecutive_losses} consecutive losses only cause {pct_lost:.1f}% drawdown — survivable.")

# =========================================================
elif menu == "Position Sizing":
    st.header("📏 Position Sizing Methods")
    st.markdown("""
## Common Position Sizing Methods

### 1. Fixed Fractional
$$\\text{Position Size} = \\frac{\\text{Capital} \\times \\text{Risk}\\%}{\\text{Stop Loss Distance}}$$

### 2. Kelly Criterion
$$f^* = \\frac{p \\times b - q}{b} = p - \\frac{q}{b}$$
where p = win probability, q = 1-p, b = win/loss ratio

### 3. Volatility-Based (ATR)
$$\\text{Units} = \\frac{\\text{Risk Amount}}{\\text{ATR} \\times \\text{multiple}}$$

### 4. Equal Weight
$$\\text{Position Size} = \\frac{\\text{Capital}}{\\text{Number of Positions}}$$
""")

    col1, col2 = st.columns(2)
    with col1:
        capital_ps = st.number_input("Capital (₹)", value=1000000.0, key="ps_cap")
        win_prob = st.number_input("Win Probability (%)", value=55.0)/100
        win_loss_b = st.number_input("Win/Loss Ratio (b)", value=1.5)

    kelly_f = win_prob - (1-win_prob)/win_loss_b
    kelly_half = kelly_f/2  # half-kelly common in practice

    with col2:
        st.metric("Full Kelly Fraction", pct(kelly_f*100))
        st.metric("Half Kelly (recommended)", pct(kelly_half*100))
        st.metric("Position Size (Half Kelly)", cr(capital_ps*max(kelly_half,0)))

    if kelly_f < 0:
        st.error("❌ Negative Kelly fraction — this strategy has NEGATIVE EDGE. Do not trade with real money!")
    elif kelly_f > 0.25:
        st.warning(f"⚠️ Kelly suggests {pct(kelly_f*100)} — very aggressive. Most professionals use HALF or QUARTER Kelly to reduce volatility of returns.")
    else:
        st.success(f"✅ Kelly fraction {pct(kelly_f*100)} is reasonable. Half-Kelly ({pct(kelly_half*100)}) reduces variance while retaining most of the growth rate.")

    st.subheader("Kelly Criterion vs Capital Growth")
    fractions = np.linspace(0, min(kelly_f*2, 1) if kelly_f>0 else 0.5, 50)
    growth_rates = [win_prob*np.log(1+f*win_loss_b) + (1-win_prob)*np.log(1-f) if f<1 else -np.inf for f in fractions]
    fig = go.Figure(go.Scatter(x=fractions*100, y=growth_rates, mode='lines', line=dict(color='#174EA6', width=2)))
    fig.add_vline(x=kelly_f*100, line_dash='dash', line_color='green', annotation_text='Full Kelly')
    fig.add_vline(x=kelly_half*100, line_dash='dot', line_color='orange', annotation_text='Half Kelly')
    fig.update_layout(title="Expected Growth Rate vs Bet Size (Kelly Curve)",
                      xaxis_title="Fraction of Capital Bet (%)", yaxis_title="Expected Log Growth Rate", height=350)
    st.plotly_chart(fig, use_container_width=True)

# =========================================================
elif menu == "Order Types & Execution":
    st.header("📋 Order Types & Execution in Algo Trading")
    st.markdown("""
## Common Order Types

| Order Type | Description | Use Case |
|---|---|---|
| **Market Order** | Execute immediately at best available price | Urgent execution; accept slippage |
| **Limit Order** | Execute only at specified price or better | Price control; risk of non-execution |
| **Stop Loss (SL)** | Triggers market order when price hits trigger | Risk management |
| **Stop Loss Limit (SL-L)** | Triggers limit order when price hits trigger | Risk management with price control |
| **Bracket Order** | Entry + Target + Stop Loss in one order | Automated risk/reward management |
| **GTC (Good Till Cancelled)** | Remains active until executed or cancelled | Standing orders |
| **IOC (Immediate or Cancel)** | Execute immediately or cancel | Fast markets, avoid resting orders |
| **Iceberg Order** | Large order split into smaller visible chunks | Minimise market impact |

## Order Execution Algorithms (Institutional)

| Algorithm | Purpose |
|---|---|
| **TWAP** (Time-Weighted Average Price) | Spread execution evenly over time |
| **VWAP** (Volume-Weighted Average Price) | Match execution to volume profile |
| **POV** (Percentage of Volume) | Execute as a % of market volume |
| **Implementation Shortfall** | Minimise difference vs decision price |
""")

    st.subheader("TWAP vs VWAP Simulator")
    col1, col2 = st.columns(2)
    with col1:
        order_size = st.number_input("Total Order Size (shares)", value=10000)
        n_intervals = st.slider("Number of intervals", 5, 20, 10)

    # Simulated volume profile (U-shaped - high at open and close)
    intervals = np.arange(1, n_intervals+1)
    volume_profile = 100 + 50*np.abs(np.sin(np.pi*(intervals-1)/(n_intervals-1)))**2 * np.array([2 if i in [0,n_intervals-1] else 1 for i in range(n_intervals)])
    volume_profile = volume_profile / volume_profile.sum()

    twap_alloc = np.ones(n_intervals)/n_intervals * order_size
    vwap_alloc = volume_profile * order_size

    with col2:
        st.metric("TWAP per interval", f"{twap_alloc[0]:.0f} shares (constant)")
        st.metric("VWAP varies", f"{vwap_alloc.min():.0f} to {vwap_alloc.max():.0f} shares")

    fig = go.Figure()
    fig.add_trace(go.Bar(x=intervals, y=twap_alloc, name='TWAP allocation', marker_color='#174EA6', opacity=0.7))
    fig.add_trace(go.Bar(x=intervals, y=vwap_alloc, name='VWAP allocation', marker_color='#F5A623', opacity=0.7))
    fig.update_layout(title="TWAP vs VWAP Order Slicing", barmode='group',
                      xaxis_title="Time Interval", yaxis_title="Shares to Execute", height=350)
    st.plotly_chart(fig, use_container_width=True)

# =========================================================
elif menu == "Market Microstructure & Slippage":
    st.header("🔬 Market Microstructure & Slippage")
    st.markdown("""
## What is Slippage?

**Slippage** = Difference between EXPECTED execution price and ACTUAL execution price.

$$\\text{Slippage} = P_{\\text{actual}} - P_{\\text{expected}}$$

## Causes of Slippage

1. **Bid-Ask Spread** — market orders cross the spread
2. **Market Impact** — large orders move the price
3. **Latency** — delay between signal and execution
4. **Volatility** — prices move fast in volatile markets

## Bid-Ask Spread Cost

$$\\text{Round-trip cost} \\approx \\text{Bid-Ask Spread}$$

For a liquid stock like Reliance: spread ≈ ₹0.05-0.10 on a ₹2,800 stock = negligible
For an illiquid small-cap: spread could be ₹2-5 on a ₹200 stock = 1-2.5%!
""")

    col1, col2 = st.columns(2)
    with col1:
        order_value = st.number_input("Order Value (₹)", value=500000.0)
        bid_ask_spread_pct = st.number_input("Bid-Ask Spread (%)", value=0.05)
        avg_daily_volume = st.number_input("Average Daily Volume (₹)", value=50000000.0)
        latency_ms = st.number_input("Latency (milliseconds)", value=50)
        vol_intraday = st.number_input("Intraday Volatility (% per minute)", value=0.05)

    spread_cost = order_value * bid_ask_spread_pct/100
    pct_of_adv = order_value/avg_daily_volume*100
    # Market impact - simplified square root model
    market_impact_pct = 0.1 * np.sqrt(pct_of_adv)
    market_impact_cost = order_value*market_impact_pct/100
    latency_cost = order_value * (vol_intraday/100) * (latency_ms/60000)
    total_slippage = spread_cost + market_impact_cost + latency_cost

    with col2:
        st.metric("Spread Cost", cr(spread_cost))
        st.metric("% of Avg Daily Volume", pct(pct_of_adv))
        st.metric("Market Impact Cost", cr(market_impact_cost))
        st.metric("Latency Cost (est.)", cr(latency_cost))
        st.metric("Total Estimated Slippage", cr(total_slippage), pct(total_slippage/order_value*100))

    if pct_of_adv > 5:
        st.error(f"⚠️ Order is {pct(pct_of_adv)} of ADV — significant market impact expected. Consider splitting the order (TWAP/VWAP).")
    else:
        st.success(f"✅ Order is only {pct(pct_of_adv)} of ADV — market impact should be minimal.")

    st.info("""
**Why this matters for backtests:** A strategy that looks profitable on
HISTORICAL CLOSING PRICES may be UNPROFITABLE in live trading once slippage,
spread costs, and market impact are accounted for — especially for
high-frequency or large-size strategies.
""")

# =========================================================
elif menu == "Overfitting & Common Pitfalls":
    st.header("⚠️ Overfitting & Common Pitfalls in Algo Trading")

    pitfalls = {
        "Overfitting (Curve Fitting)": {
            "description": "Optimising strategy parameters so precisely to historical data that the strategy fails on new data.",
            "example": "Testing 50 different MA combinations and picking the one with the best historical Sharpe ratio — that combination was likely 'lucky' on THIS data.",
            "solution": "Use out-of-sample testing, walk-forward analysis, and keep parameters simple/robust."
        },
        "Look-Ahead Bias": {
            "description": "Using information in the backtest that would NOT have been available at the time of the trade.",
            "example": "Using the day's CLOSING price to generate a signal, then assuming you could trade at that SAME closing price.",
            "solution": "Always lag signals by at least one period; use only information available BEFORE the trade decision."
        },
        "Survivorship Bias": {
            "description": "Testing only on companies/assets that still exist today, ignoring those that went bankrupt or were delisted.",
            "example": "Backtesting Nifty 50 strategy using TODAY's Nifty 50 constituents for the past 10 years — but some stocks were added/removed.",
            "solution": "Use point-in-time index constituents and include delisted/failed companies in the universe."
        },
        "Transaction Cost Neglect": {
            "description": "Ignoring brokerage, taxes (STT), slippage, and impact costs that erode returns.",
            "example": "A strategy with 200 trades/year showing 30% gross return might show 5% net return after Indian transaction costs (STT, brokerage, GST, stamp duty).",
            "solution": "Always backtest NET of realistic transaction costs — Indian STT alone can be 0.1-0.025% per leg."
        },
        "Data Snooping": {
            "description": "Testing many strategies on the same dataset until one 'works' by chance.",
            "example": "Testing 100 random technical indicators — by pure chance, 5 of them will show 'significant' results at the 5% level.",
            "solution": "Use proper statistical significance testing; reserve a true out-of-sample test set never touched during research."
        },
        "Regime Change Risk": {
            "description": "A strategy that worked in one market regime (e.g., low rates, low volatility) may fail when conditions change.",
            "example": "Mean reversion strategies that worked from 2010-2020 (low vol regime) struggled in 2022's high-inflation, rising-rate regime.",
            "solution": "Test across multiple market regimes; build in regime-detection or adaptive parameters."
        },
    }

    for name, details in pitfalls.items():
        with st.expander(f"⚠️ {name}"):
            st.markdown(f"**What it is:** {details['description']}")
            st.warning(f"**Example:** {details['example']}")
            st.success(f"**Solution:** {details['solution']}")

    st.subheader("🔢 Out-of-Sample Testing Visualisation")
    np.random.seed(99)
    in_sample = generate_price_series(seed=99, n=200, trend=0.0008, vol=0.01)
    out_sample = generate_price_series(seed=199, n=100, trend=-0.0001, vol=0.015)
    out_sample['Date'] = pd.date_range(start=in_sample['Date'].iloc[-1], periods=101, freq='B')[1:]

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=in_sample['Date'], y=in_sample['Close'], name='In-Sample (training)', line=dict(color='#157A42')))
    fig.add_trace(go.Scatter(x=out_sample['Date'], y=out_sample['Close'], name='Out-of-Sample (testing)', line=dict(color='#C03B3B')))
    fig.add_vline(x=in_sample['Date'].iloc[-1], line_dash='dash', line_color='gray', annotation_text='Train/Test Split')
    fig.update_layout(title="In-Sample vs Out-of-Sample Performance — A strategy may look great in-sample but degrade out-of-sample", height=350)
    st.plotly_chart(fig, use_container_width=True)

# =========================================================
elif menu == "High-Frequency Trading (HFT) Overview":
    st.header("⚡ High-Frequency Trading (HFT) Overview")
    st.markdown("""
## What is HFT?

HFT involves executing a large number of orders at extremely high speeds
(microseconds to milliseconds), often holding positions for seconds or less.

## Key HFT Strategies

| Strategy | Description |
|---|---|
| **Latency Arbitrage** | Exploit speed advantages to trade on information before others |
| **Market Making** | Continuously provide liquidity, profit from bid-ask spread |
| **Statistical Arbitrage** | Very short-term mean reversion across correlated instruments |
| **Order Anticipation** | Detect large orders and trade ahead (controversial) |
| **Index Arbitrage** | Exploit temporary mispricing between index and constituents |

## Infrastructure Requirements

- **Co-location** — servers placed PHYSICALLY at the exchange (NSE Mumbai)
- **Direct Market Access (DMA)** — bypass broker order routing delays
- **FPGA/ASIC hardware** — specialised chips for ultra-low latency
- **Microwave/Fibre networks** — fastest possible data transmission

## HFT in India

- SEBI regulates co-location access — must be offered to ALL members equally
- **Tick-by-tick data** feeds available from NSE/BSE for algo trading
- Minimum order-to-trade ratio rules to prevent excessive order flooding
- HFT estimated to be **40-50% of NSE cash market volume**

## Criticisms of HFT

- **"Front-running" concerns** — detecting and trading ahead of large orders
- **Flash crashes** — HFT algorithms can amplify volatility in extreme events
- **Unequal access** — co-location favours well-capitalised firms
- **"Phantom liquidity"** — HFT market makers can withdraw liquidity instantly in stress
""")

    st.info("""
**For MBA students:** HFT is largely INACCESSIBLE to retail/individual traders
due to infrastructure costs (₹crores for co-location, dedicated infrastructure).
However, understanding HFT helps explain modern market dynamics — bid-ask
spreads, liquidity patterns, and why simple strategies based on "obvious"
patterns rarely work (HFT firms exploit them in microseconds).
""")

# =========================================================
elif menu == "Algo Trading in India — Regulations":
    st.header("🇮🇳 Algorithmic Trading Regulations in India")
    st.markdown("""
## SEBI's Algo Trading Framework

| Requirement | Detail |
|---|---|
| **Approval** | All algo strategies must be approved by the exchange via the broker |
| **Algo ID / Tagging** | Each order generated by an algo must carry a unique algo ID |
| **API Access** | Retail algo trading via broker-provided APIs (Kite Connect, etc.) |
| **Order-to-Trade Ratio** | Limits on orders relative to trades to prevent quote stuffing |
| **Co-location** | Must be offered on equal, transparent terms to all members |
| **Risk Management** | Brokers must have pre-trade risk checks (margin, position limits) |
| **Audit Trail** | Complete logs of algo decisions must be maintained |

## 2025 SEBI Framework for Retail Algo Trading

SEBI introduced a framework requiring:
- Retail algo strategies to be registered with the broker
- Brokers to empanel algo providers and verify strategies
- Static algo IDs for transparency to exchanges
- Strategy "Apps" (registered algos) used by retail clients to be auditable

## Key Platforms for Algo Trading in India

| Platform | Type |
|---|---|
| **Zerodha Kite Connect** | REST API for retail algo trading |
| **Upstox API** | REST/WebSocket API |
| **AngelOne SmartAPI** | API for algo trading |
| **Interactive Brokers TWS API** | For global + Indian markets |
| **NSE NOW / Co-location** | Institutional infrastructure |
| **AlgoTest, Streak, Tradetron** | No-code/low-code algo platforms for retail |

## Taxes & Costs Specific to India

| Cost | Rate (approximate) |
|---|---|
| **STT (Securities Transaction Tax)** | 0.1% (delivery), 0.025% (intraday sell), options: 0.0625% on premium |
| **Brokerage** | ₹0-20 per order (discount brokers) |
| **Exchange Transaction Charges** | ~0.00325% |
| **GST** | 18% on brokerage + transaction charges |
| **Stamp Duty** | 0.015% (buy side, varies by state) |
| **SEBI Turnover Fee** | ₹10 per crore |

**Total round-trip cost for intraday equity:** Approximately 0.05-0.1% — can
significantly impact high-frequency strategies with thin per-trade margins.
""")

# =========================================================
elif menu == "Build Your Own Strategy":
    st.header("🛠️ Build Your Own Strategy")
    st.markdown("Combine multiple indicators to build a custom strategy and see how it performs.")

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Strategy Rules")
        use_ma = st.checkbox("Use MA Crossover filter", value=True)
        if use_ma:
            ma_short = st.slider("MA Short", 5, 30, 20, key="custom_ma_s")
            ma_long = st.slider("MA Long", 30, 100, 50, key="custom_ma_l")
        use_rsi = st.checkbox("Use RSI filter", value=False)
        if use_rsi:
            rsi_thresh = st.slider("RSI Buy below", 20, 50, 30, key="custom_rsi")
        use_breakout = st.checkbox("Use Breakout filter", value=False)
        if use_breakout:
            breakout_period = st.slider("Breakout period", 10, 50, 20, key="custom_bo")

        seed_custom = st.number_input("Market Seed", value=77, min_value=1, key="custom_seed")

    df = generate_price_series(seed=seed_custom, n=400, trend=0.0003, vol=0.012)
    df['Returns'] = df['Close'].pct_change()

    signals = pd.Series(1, index=df.index)  # default: always in market

    if use_ma:
        df['SMA_s'] = df['Close'].rolling(ma_short).mean()
        df['SMA_l'] = df['Close'].rolling(ma_long).mean()
        ma_signal = (df['SMA_s']>df['SMA_l']).astype(int)
        signals = signals & ma_signal

    if use_rsi:
        delta = df['Close'].diff()
        gain = delta.where(delta>0,0); loss=-delta.where(delta<0,0)
        rs = gain.rolling(14).mean()/loss.rolling(14).mean()
        df['RSI']=100-(100/(1+rs))
        rsi_signal = (df['RSI']<rsi_thresh+20).astype(int)  # loosely: not extremely overbought
        signals = signals & rsi_signal

    if use_breakout:
        df['Upper_Ch']=df['Close'].rolling(breakout_period).max()
        bo_signal = (df['Close']>=df['Upper_Ch'].shift(1)*0.99).astype(int)
        signals = signals & bo_signal

    df['Position'] = signals
    df['Strategy_Returns'] = df['Position'].shift(1)*df['Returns']
    df['Cum_Strategy'] = (1+df['Strategy_Returns'].fillna(0)).cumprod()
    df['Cum_BuyHold'] = (1+df['Returns'].fillna(0)).cumprod()

    with col2:
        total_ret = (df['Cum_Strategy'].iloc[-1]-1)*100
        bh_ret = (df['Cum_BuyHold'].iloc[-1]-1)*100
        days_in_market = df['Position'].sum()
        st.metric("Strategy Return", pct(total_ret))
        st.metric("Buy & Hold Return", pct(bh_ret))
        st.metric("Days in Market", f"{int(days_in_market)}/{len(df)}")
        ann_vol = df['Strategy_Returns'].std()*np.sqrt(252)*100
        st.metric("Annualised Volatility", pct(ann_vol))
        if ann_vol > 0:
            sharpe_custom = (total_ret/len(df)*252 - 7)/ann_vol
            st.metric("Approx. Sharpe Ratio", round(sharpe_custom,2))

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=df['Date'], y=df['Cum_Strategy'], name='Your Strategy', line=dict(color='#157A42', width=2)))
    fig.add_trace(go.Scatter(x=df['Date'], y=df['Cum_BuyHold'], name='Buy & Hold', line=dict(color='gray', width=2, dash='dash')))
    fig.update_layout(title="Your Custom Strategy vs Buy & Hold", height=400)
    st.plotly_chart(fig, use_container_width=True)

    st.info("Try different combinations and seeds. Notice how adding MORE filters often means FEWER trades — sometimes better, sometimes worse. There's no free lunch!")

# =========================================================
elif menu == "Step-by-Step Solver":
    st.header("🧠 Step-by-Step Solver")
    problem = st.selectbox("Choose Problem", [
        "RSI Calculation",
        "Sharpe Ratio",
        "Kelly Criterion",
        "Position Size (Fixed Fractional)",
        "Z-score (Pairs Trading)",
        "CAGR",
    ])

    if problem == "RSI Calculation":
        avg_gain = st.number_input("Average Gain (14-period)", value=2.5)
        avg_loss = st.number_input("Average Loss (14-period)", value=1.5)
        rs = avg_gain/avg_loss
        rsi = 100-(100/(1+rs))
        st.write("**RS = Avg Gain / Avg Loss**")
        st.latex(f"RS = {avg_gain}/{avg_loss} = {round(rs,4)}")
        st.write("**RSI = 100 - 100/(1+RS)**")
        st.latex(f"RSI = 100 - 100/(1+{round(rs,4)}) = {round(rsi,2)}")
        if rsi>70: st.error(f"RSI={round(rsi,2)} → OVERBOUGHT")
        elif rsi<30: st.success(f"RSI={round(rsi,2)} → OVERSOLD")
        else: st.info(f"RSI={round(rsi,2)} → NEUTRAL")

    elif problem == "Sharpe Ratio":
        rp=st.number_input("Portfolio Return (%)",value=18.0)
        rf=st.number_input("Risk-free Rate (%)",value=7.0)
        sigma_p=st.number_input("Portfolio Std Dev (%)",value=15.0)
        sharpe=(rp-rf)/sigma_p
        st.write("**Sharpe = (Rp-Rf)/σp**")
        st.latex(f"= ({rp}-{rf})/{sigma_p} = {round(sharpe,4)}")

    elif problem == "Kelly Criterion":
        p=st.number_input("Win Probability (%)",value=55.0)/100
        b=st.number_input("Win/Loss Ratio (b)",value=1.5)
        kelly=p-(1-p)/b
        st.write("**Kelly f* = p - (1-p)/b**")
        st.latex(f"= {p} - (1-{p})/{b} = {round(kelly,4)}")
        st.success(f"Kelly fraction = {pct(kelly*100)}. Half-Kelly = {pct(kelly*50)}")

    elif problem == "Position Size (Fixed Fractional)":
        capital=st.number_input("Capital (₹)",value=1000000.0)
        risk_pct=st.number_input("Risk per trade (%)",value=1.0)
        stop_pct=st.number_input("Stop loss distance (%)",value=2.0)
        risk_amt=capital*risk_pct/100
        pos_size=risk_amt/(stop_pct/100)
        st.write("**Position Size = (Capital × Risk%) / Stop%**")
        st.latex(f"= ({capital}\\times{risk_pct}\\%)/{stop_pct}\\% = ₹{round(pos_size,2):,.2f}")

    elif problem == "Z-score (Pairs Trading)":
        spread=st.number_input("Current Spread",value=45.0)
        mean_spread=st.number_input("Mean Spread (30d)",value=30.0)
        std_spread=st.number_input("Std Dev of Spread",value=8.0)
        z=(spread-mean_spread)/std_spread
        st.write("**Z = (Spread - Mean) / StdDev**")
        st.latex(f"= ({spread}-{mean_spread})/{std_spread} = {round(z,4)}")
        if abs(z)>2: st.success(f"|Z|={round(abs(z),2)} > 2 → ENTRY SIGNAL")
        else: st.info(f"|Z|={round(abs(z),2)} ≤ 2 → No signal")

    elif problem == "CAGR":
        beginning=st.number_input("Beginning Value (₹)",value=100000.0)
        ending=st.number_input("Ending Value (₹)",value=150000.0)
        years_c=st.number_input("Years",value=3.0)
        cagr=((ending/beginning)**(1/years_c)-1)*100
        st.write("**CAGR = (Ending/Beginning)^(1/years) - 1**")
        st.latex(f"= ({ending}/{beginning})^{{1/{years_c}}} - 1 = {round(cagr,2)}\\%")

# =========================================================
elif menu == "Quiz Engine":
    st.header("📝 Algo Trading Quiz Engine")
    if "algo_quiz_idx" not in st.session_state: st.session_state.algo_quiz_idx=0

    questions = [
        {"q":"Avg Gain=3.0, Avg Loss=2.0 (14-period). What is RSI?",
         "ans":round(100-100/(1+3.0/2.0),2),"hint":"RS=AvgGain/AvgLoss; RSI=100-100/(1+RS)"},
        {"q":"Rp=20%, Rf=7%, σp=16%. What is Sharpe Ratio?",
         "ans":round((20-7)/16,4),"hint":"Sharpe=(Rp-Rf)/σp"},
        {"q":"Win prob=60%, Win/Loss ratio=1.2. What is Kelly fraction (%)?",
         "ans":round((0.6-(1-0.6)/1.2)*100,2),"hint":"f*=p-(1-p)/b, then ×100 for %"},
        {"q":"Spread=50, Mean=35, StdDev=6. What is the Z-score?",
         "ans":round((50-35)/6,4),"hint":"Z=(Spread-Mean)/StdDev"},
        {"q":"Capital=₹500,000, Risk=2%, Stop=4%. What is position size (₹)?",
         "ans":round(500000*0.02/0.04,2),"hint":"Position Size=(Capital×Risk%)/Stop%"},
    ]
    if st.button("🔄 New Question"): st.session_state.algo_quiz_idx=random.randint(0,len(questions)-1); st.rerun()
    qd=questions[st.session_state.algo_quiz_idx]
    st.markdown(f"**Q:** {qd['q']}")
    ans=st.number_input("Your Answer",value=0.0,step=0.01,key="algo_quiz_ans")
    if st.button("Submit"):
        if abs(ans-qd["ans"])<max(0.05,abs(qd["ans"])*0.02):
            st.success(f"✅ Correct! = {qd['ans']}")
            st.balloons()
        else: st.error(f"❌ Answer = {qd['ans']}")
    if st.checkbox("Hint"): st.info(f"💡 {qd['hint']}")

# =========================================================
elif menu == "Formula Cheat Sheet":
    st.header("📘 Algo Trading — Formula Cheat Sheet")
    formulas = """
ALGORITHMIC TRADING — COMPLETE FORMULA REFERENCE
=====================================================

TECHNICAL INDICATORS
─────────────────────────────────────────────────
SMA (n-period) = (1/n) × Σ Price[t-i] for i=0 to n-1
EMA = Price_today × k + EMA_yesterday × (1-k), where k=2/(n+1)

RSI:
  RS = Avg Gain (n-period) / Avg Loss (n-period)
  RSI = 100 - 100/(1+RS)
  RSI>70 = Overbought | RSI<30 = Oversold

MACD = EMA12 - EMA26
  Signal Line = EMA9(MACD)
  Histogram = MACD - Signal Line

Bollinger Bands:
  Middle = SMA(n)
  Upper = SMA(n) + k×σ(n)
  Lower = SMA(n) - k×σ(n)
  (k typically = 2)

Donchian Channel:
  Upper = Max(High, n-period)
  Lower = Min(Low, n-period)

PAIRS TRADING
─────────────────────────────────────────────────
Spread = Price_A - β × Price_B
Z-score = (Spread - Mean_Spread) / StdDev_Spread
Entry: |Z| > 2 | Exit: |Z| < 0.5

PERFORMANCE METRICS
─────────────────────────────────────────────────
CAGR = (Ending/Beginning)^(1/years) - 1
Sharpe Ratio = (Rp - Rf) / σp
Sortino Ratio = (Rp - Rf) / Downside σ
Calmar Ratio = CAGR / |Max Drawdown|
Max Drawdown = (Trough - Peak) / Peak
Win Rate = Winning Trades / Total Trades
Profit Factor = Gross Profit / Gross Loss
Expectancy = (Win% × Avg Win) - (Loss% × Avg Loss)

POSITION SIZING
─────────────────────────────────────────────────
Fixed Fractional:
  Position Size = (Capital × Risk%) / Stop Loss%

Kelly Criterion:
  f* = p - (1-p)/b
  (p=win prob, b=win/loss ratio)
  Half-Kelly = f*/2 (commonly used, lower variance)

ATR-Based:
  Units = Risk Amount / (ATR × multiple)

SLIPPAGE & COSTS (INDIA)
─────────────────────────────────────────────────
STT (Intraday equity sell) ≈ 0.025%
STT (Delivery) ≈ 0.1% (both sides)
STT (Options, on premium) ≈ 0.0625% (sell side)
Exchange Transaction Charge ≈ 0.00325%
GST = 18% on (brokerage + transaction charges)
Stamp Duty ≈ 0.015% (buy side)

Total Slippage ≈ Spread Cost + Market Impact + Latency Cost
Market Impact (simplified) ∝ √(Order Size / ADV)

KEY RULES
─────────────────────────────────────────────────
- Always lag signals by ≥1 period (avoid look-ahead bias)
- Test out-of-sample, not just in-sample
- Account for transaction costs in EVERY backtest
- Expectancy > 0 is the minimum requirement
- Half-Kelly or less for real-money position sizing
- Sharpe > 1 is good; > 2 is excellent (rare, verify it!)
- Diversify across UNCORRELATED strategies, not just assets
=====================================================
"""
    st.text_area("Reference", formulas, height=700)
    st.download_button("📥 Download", data=formulas, file_name="Algo_Trading_Formulas.txt")

# =========================================================
elif menu == "Case Study — Nifty MA Crossover":
    st.header("📚 Case Study: 50-200 Day MA Crossover on Nifty 50")
    st.markdown("""
## The "Golden Cross / Death Cross" on Nifty 50

One of the most famous (and debated) trend-following signals:
when the **50-day SMA crosses the 200-day SMA**.

## Historical Context (Illustrative)

| Event | Approx Date | Nifty Level | Outcome (next 6 months) |
|---|---|---|---|
| Golden Cross | Mid-2020 (post-COVID crash recovery) | ~10,000 | Strong rally to ~13,000 (+30%) |
| Death Cross | Early 2020 (COVID crash) | ~10,800 | Crashed to ~7,600 (-30%) within weeks |
| Golden Cross | 2023 | ~18,500 | Gradual rally to ~22,000 (+19%) |

## Why It "Worked" These Times

- Major trend changes (COVID crash, COVID recovery) were SUSTAINED moves
- 50/200 MA crossover is a LAGGING indicator — confirms trend AFTER it starts
- Worked well because the underlying trends were LONG and STRONG
""")

    # Simulate a realistic scenario
    np.random.seed(2020)
    n=600
    # Simulate: decline, crash, recovery, plateau
    segment1 = np.random.normal(0.0002, 0.008, 150)  # gradual rise
    segment2 = np.random.normal(-0.025, 0.03, 30)    # crash
    segment3 = np.random.normal(0.003, 0.015, 120)   # sharp recovery
    segment4 = np.random.normal(0.0005, 0.010, 300)  # gradual continued rise
    returns = np.concatenate([segment1,segment2,segment3,segment4])
    prices=[10000]
    for ret in returns: prices.append(prices[-1]*(1+ret))
    dates=pd.date_range(start='2019-09-01',periods=len(prices),freq='B')
    df_case=pd.DataFrame({"Date":dates,"Close":prices})
    df_case['SMA50']=df_case['Close'].rolling(50).mean()
    df_case['SMA200']=df_case['Close'].rolling(200).mean()
    df_case['Signal']=np.where(df_case['SMA50']>df_case['SMA200'],1,0)
    df_case['Cross']=df_case['Signal'].diff()

    fig=go.Figure()
    fig.add_trace(go.Scatter(x=df_case['Date'],y=df_case['Close'],name='Nifty (simulated)',line=dict(color='black',width=1)))
    fig.add_trace(go.Scatter(x=df_case['Date'],y=df_case['SMA50'],name='50-day SMA',line=dict(color='#174EA6',width=2)))
    fig.add_trace(go.Scatter(x=df_case['Date'],y=df_case['SMA200'],name='200-day SMA',line=dict(color='#C03B3B',width=2)))
    golden=df_case[df_case['Cross']==1]; death=df_case[df_case['Cross']==-1]
    fig.add_trace(go.Scatter(x=golden['Date'],y=golden['Close'],mode='markers',name='Golden Cross',
                              marker=dict(symbol='star',size=14,color='gold')))
    fig.add_trace(go.Scatter(x=death['Date'],y=death['Close'],mode='markers',name='Death Cross',
                              marker=dict(symbol='x',size=12,color='black')))
    fig.update_layout(title="Simulated Nifty 50 — COVID Crash & Recovery: Golden/Death Cross", height=450)
    st.plotly_chart(fig, use_container_width=True)

    df_case['Returns']=df_case['Close'].pct_change()
    df_case['Strategy_Returns']=df_case['Signal'].shift(1)*df_case['Returns']
    cum_strat=(1+df_case['Strategy_Returns'].fillna(0)).cumprod()
    cum_bh=(1+df_case['Returns'].fillna(0)).cumprod()

    col1,col2,col3=st.columns(3)
    col1.metric("Strategy Return",pct((cum_strat.iloc[-1]-1)*100))
    col2.metric("Buy & Hold Return",pct((cum_bh.iloc[-1]-1)*100))
    col3.metric("Number of Crosses",int((df_case['Cross'].abs()==1).sum()))

    st.subheader("🎓 Discussion Questions")
    st.markdown("""
1. The 50/200 MA crossover is a **lagging** indicator. How much of the
   COVID crash had ALREADY happened by the time the "Death Cross" triggered?
2. In a RANGE-BOUND market (no major trend), how many false signals
   (whipsaws) would this strategy generate? What would that cost in
   transaction fees alone?
3. If this strategy is so simple and "famous," why hasn't it been
   arbitraged away by sophisticated investors? (Hint: think about
   capacity, crowding, and regime-dependence)
4. How would you MODIFY this strategy to reduce whipsaws in range-bound
   markets while still catching major trends?
""")

    st.warning("""
**The Honest Truth:** Simple, well-known technical patterns like MA crossovers
have been studied extensively. Academic evidence on their standalone
profitability (after costs) is MIXED at best in modern, efficient markets.
They remain useful as ONE INPUT among many (regime filters, risk management
tools) — but rarely as a standalone "money machine."
""")
