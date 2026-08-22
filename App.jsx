import { useState } from 'react'
import './App.css'

const features = [
  {
    number: '01',
    title: 'Private by design',
    text: 'Keep sensitive strategy and market data under your control.',
  },
  {
    number: '02',
    title: 'Adaptive intelligence',
    text: 'Uses user behaviour to give insights that react to changing market conditions.',
  },
  {
    number: '03',
    title: 'Derivative clarity',
    text: 'Turn complex derivative information into clearer decisions.',
  },
]
const signals = [
  { label: 'Market regime', value: 'Adaptive', tone: 'positive' },
  { label: 'Volatility signal', value: 'Elevated', tone: 'warning' },
  { label: 'Privacy status', value: 'Protected', tone: 'positive' },
]
function App() {
  const [hasExplored, setHasExplored] = useState(false)

  const handleExplore = () => {
    setHasExplored(true)
  }

  return (
    <main>
      <nav className="navbar">
        <a className="logo" href="#top">
          NEXORA<span>.</span>
        </a>

        <a className="nav-link" href="#platform">
          Platform
        </a>
      </nav>

      <section className="hero" id="top">
        <p className="eyebrow">PRIVATE MARKET INTELLIGENCE</p>

        <h1>
          Adaptive derivatives,
          <br />
          intelligently private.
        </h1>

        <p className="hero-text">
          NEXORA brings private and dynamic analysis to complex derivative
          workflows—designed for clarity, speed, and control.
        </p>

        <button onClick={handleExplore} className="primary-button">
          {hasExplored ? 'Platform unlocked' : 'Explore NEXORA'}
        </button>

        {hasExplored && (
         <div className="platform-preview">
  <div className="preview-heading">
    <div>
      <p className="eyebrow">NEXORA INTELLIGENCE</p>
      <h2>Workspace overview</h2>
    </div>

    <span className="live-status">● Demo mode</span>
  </div>

  <div className="signal-grid">
    {signals.map((signal) => (
      <article className="signal-card" key={signal.label}>
        <p>{signal.label}</p>
        <strong className={signal.tone}>{signal.value}</strong>
      </article>
    ))}
  </div>
</div>
        )}
      </section>

      <section className="features" id="platform">
        {features.map((feature) => (
          <article className="feature-card" key={feature.number}>
            <span>{feature.number}</span>
            <h2>{feature.title}</h2>
            <p>{feature.text}</p>
          </article>
        ))}
      </section>
    </main>
  )
}

export default App