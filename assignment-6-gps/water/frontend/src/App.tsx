import { useEffect, useRef, useState } from 'react' // เพิ่ม useRef ด้วย
import './App.css'
import { Bar } from 'react-chartjs-2'
import {
  Chart as ChartJS,
  BarElement,
  CategoryScale,
  LinearScale,
  Tooltip,
  Legend,
} from 'chart.js'
import axios from 'axios'
import bannerImage from './assets/banner.png'


ChartJS.register(BarElement, CategoryScale, LinearScale, Tooltip, Legend)

const API_BASE = import.meta.env.VITE_API_BASE
const GOAL_API_BASE = import.meta.env.VITE_GOAL_API_BASE
const VITE_RECOMMEND_API_BASE = import.meta.env.VITE_RECOMMEND_API_BASE
const DEFAULT_GOAL = 2000

function App() {
  const [amount, setAmount] = useState(0)
  const [goal, setGoal] = useState(DEFAULT_GOAL)
  const [totalToday, setTotalToday] = useState(0)
  const [history, setHistory] = useState<{ date: string; amount_ml: number }[]>([])
  const [successDays, setSuccessDays] = useState(0)
  const [sumTotal, setSumTotal] = useState(0)
  const trackerRef = useRef<HTMLDivElement>(null)
  const [weight, setWeight] = useState(0)
  const [age, setAge] = useState(0)
  const [gender, setGender] = useState('male')
  const [recommendationResult, setRecommendationResult] = useState('')

  const today = new Date().toISOString().slice(0, 10)

  const fetchGoal = async () => {
    try {
      const res = await fetch(`${GOAL_API_BASE}?user=demoUser`)
      const data = await res.json()
      if (data.length > 0) {
        const goalValue = Number(data[0].target_ml)
        setGoal(goalValue)
        return goalValue
      }
    } catch (error) {
      console.error("Error fetching goal:", error)
    }
    return DEFAULT_GOAL
  }

  const fetchHistory = async (currentGoal: number) => {
    try {
      const res = await fetch(`${API_BASE}/history?user=demoUser`)
      const data = await res.json()
      setHistory(data)

      const todaySum = data
        .filter((r: any) => r.date === today)
        .reduce((acc: number, r: any) => acc + r.amount_ml, 0)

      const sum = data.reduce((acc: number, r: any) => acc + r.amount_ml, 0)

      const days = [...new Set(data.map((r: any) => r.date))]
      const passed = days.filter(
        (d) =>
          data
            .filter((r: any) => r.date === d)
            .reduce((acc: number, r: any) => acc + r.amount_ml, 0) >= currentGoal
      ).length

      setTotalToday(todaySum)
      setSumTotal(sum)
      setSuccessDays(passed)
    } catch (error) {
      console.error("Error fetching history:", error)
    }
  }

  const fetchUserInfo = async () => {
    try {
      const res = await axios.get(`${VITE_RECOMMEND_API_BASE}/`)
      const data = res.data
      if (!Array.isArray(data) || data.length === 0) {
        setRecommendationResult("No recommendation available. Please fill in the information and click 'Get Recommendation'")
        return
      }

      const latest = data[0]
      const recommendedML = Math.round(latest.recommended_liters * 1000)

      setWeight(latest.weight)
      setAge(latest.age)
      setGender(latest.gender)

      setRecommendationResult(`✨ Weight: ${latest.weight} kg\n✨ Age: ${latest.age} years\n✨ Gender: ${latest.gender}\nYou should drink ${latest.recommended_liters} L per day (≈ ${recommendedML} ml)`)
      } catch (error) {
        console.error("❌ Error occurred while loading the latest recommendation:", error)
        setRecommendationResult("Recommendation: Unable to load the latest data.")
      }

  }

  const updateGoal = async () => {
    try {
      await fetch(`${GOAL_API_BASE}/up?user=demoUser`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ user: 'demoUser', target_ml: goal }),
      })
      const newGoal = await fetchGoal()
      await fetchHistory(newGoal)
    } catch (error) {
      console.error("❗ Error updating goal:", error)
    }
  }

  const addWater = async () => {
    if (amount <= 0) return
    await fetch(`${API_BASE}/drink`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ user: 'demoUser', amount_ml: amount, date: today }),
    })
    setAmount(0)
    const currentGoal = await fetchGoal()
    fetchHistory(currentGoal)
  }

  const subtractWater = async () => {
    if (amount <= 0) return
    await fetch(`${API_BASE}/drink`, {
      method: 'PUT',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ user: 'demoUser', amount_ml: amount, date: today }),
    })
    setAmount(0)
    const currentGoal = await fetchGoal()
    fetchHistory(currentGoal)
  }

  const resetToday = async () => {
    await fetch(`${API_BASE}/reset_today`, {
      method: 'DELETE',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ user: 'demoUser', date: today }),
    })
    const currentGoal = await fetchGoal()
    fetchHistory(currentGoal)
  }

  useEffect(() => {
    const init = async () => {
      const goalValue = await fetchGoal()
      await fetchHistory(goalValue)
      fetchUserInfo()
    }
    init()
  }, [])

  const last7 = [...Array(7)].map((_, i) => {
    const d = new Date()
    d.setDate(d.getDate() - i)
    return d.toISOString().slice(0, 10)
  }).reverse()

  const chartData = {
    labels: last7,
    datasets: [
      {
        label: 'ml per day',
        data: last7.map(
          (d) =>
            history
              .filter((r) => r.date === d)
              .reduce((acc, r) => acc + r.amount_ml, 0) || 0
        ),
        backgroundColor: '#0ea5e9',
      },
    ],
  }

  return (
    <div className="dashboard space-y-8 p-4">
      {/* การ์ดหลัก */}
     <div className="banner-container">
  <img src={bannerImage} alt="Water Diary Banner" className="banner-image" />

  <button
  className="start-button"
  onClick={() => {
    trackerRef.current?.scrollIntoView({ behavior: 'smooth' })
  }}
>
  Let's Start!
</button>

</div>


      <div className="card horizontal" ref={trackerRef}>        
        <div className="card-left">
          <h1>💧 Water Intake Tracker </h1>

          <div className="goal-control">
            Goal:&nbsp;
            <input
              type="number"
              placeholder="goal"
              value={goal === 0 ? '' : goal}
              onChange={(e) => setGoal(Number(e.target.value))}
            />
            &nbsp;ml
            <button onClick={updateGoal} className="save-goal-btn">Save</button>
          </div>

          <div className="progress">
            <div
              className="progress-bar"
              style={{ width: `${(totalToday / goal) * 100}%` }}
            ></div>
          </div>

          <p className="progress-text">
            You have drunk {totalToday} / {goal} ml
          </p>

          <div className="input-group">
            <input
              type="number"
              placeholder="Amount (ml)"
              value={amount === 0 ? '' : amount}
              onChange={(e) => setAmount(Number(e.target.value))}
            />
            <div className="input-group-b">
              <button onClick={addWater} className="add-button" style={{ marginRight: '10px' }}>	Amount (ml)</button>
              <button onClick={subtractWater} className="subtract-button">Subtract</button>
            </div>
          </div>

          <div className="summary">
            <p>Total intake: <strong>{sumTotal} ml</strong></p>
            <p>
              <span style={{ fontSize: "32px" }}>🏆</span>
              	Days goal reached: <strong>{successDays} Day</strong>
            </p>
          </div>

          <div style={{ textAlign: 'center', marginTop: '16px' }}>
  <button className="reset-btn" onClick={resetToday}>Reset today</button>
</div>

        </div>

        <div className="card-right">
          <h4><span style={{ fontSize: "24px" }}>📊 Past 7 Days Stats</span></h4>
          <Bar data={chartData} />
        </div>
      </div>

      {/* การ์ดคำแนะนำด้านล่าง */}
      <div className="card bg-white rounded-xl shadow-md p-6">
        <div className="bg-white rounded-xl shadow-lg p-8 max-w-md mx-auto mt-12 mb-12">
          <h2 className="card-left1">
            <span style={{ fontSize: "32px" }}>👩‍⚕️</span>
             Water Intake Recommendation
          </h2>
          <p className="text-gray-700 mb-5">
            📌 Fill in your basic info to receive a personalized water intake recommendation
          </p>

          <div className="space-y-5">
            <label className="text-sm font-medium text-gray-700" style={{ marginRight: '5px' }}>
              Weight
            </label>
            <input
              type="number"
              placeholder="Weight (kg)"
              value={weight === 0 ? '' : weight}
              onChange={(e) => setWeight(Number(e.target.value))}
              style={{ marginRight: '20px' }}
            />

            <label className="text-sm font-medium text-gray-700" style={{ marginRight: '5px' }}>
              Age
            </label>
            <input
              type="number"
              placeholder="Age (year)"
              value={age === 0 ? '' : age}
              onChange={(e) => setAge(Number(e.target.value))}
              style={{ marginRight: '20px' }}
            />

            <label htmlFor="gender">Gender </label>
            <select style={{ marginRight: '40px' }}
              id="gender"
              value={gender}
              onChange={(e) => setGender(e.target.value)}
              className="custom-select"
            >
              <option value="male">Male</option>
              <option value="female">Female</option>
            </select>

            <button
              className="btn-rec"
              onClick={async () => {
                try {
                  const response = await axios.post(`${VITE_RECOMMEND_API_BASE}/`, {
                    weight,
                    age,
                    gender,
                    temperature: 25,
                    humidity: 50,
                  })

                  const recommendedLiters = response.data.recommended_water_liters
                  const recommendedML = Math.round(recommendedLiters * 1000)

                  setRecommendationResult(` ✨Weight: ${weight} kg \n ✨Age: ${age} year \n ✨Gender: ${gender} \nYou should drink ${recommendedLiters} L per day (≈ ${recommendedML} ml)`)
                } catch (error) {
                  console.error("❌ Error occurred while calculating the recommendation:", error)
                  setRecommendationResult('Recommendation')
                }
              }}
            >
              Get Recommendation
            </button>
{recommendationResult && (
  <div
    style={{
      backgroundColor: '#e0f2fe',
      color: '#1e3a8a',
      padding: '1.5rem',
      borderRadius: '1rem',
      fontSize: '1rem',
      boxShadow: '0 2px 8px rgba(0, 0, 0, 0.1)',
      marginTop: '1.5rem',
    }}
  >
    <strong style={{ fontSize: '1.1rem' }}>💧 Recommendation Summary</strong>
    <table style={{ width: '100%', marginTop: '1rem', borderCollapse: 'collapse' }}>
      <tbody>
        {recommendationResult.split('\n').map((line, index) => {
          const [label, value] = line.replace(/^✨|✅/, '').split(':').map((s) => s.trim())
          return (
            <tr key={index}>
              <td style={{ padding: '8px', fontWeight: 500, width: '40%' }}>{label}</td>
              <td style={{ padding: '8px' }}>{value}</td>
            </tr>
          )
        })}
      </tbody>
    </table>
  </div>
)}

          </div>
        </div>
      </div>
    </div>
  )
}

export default App