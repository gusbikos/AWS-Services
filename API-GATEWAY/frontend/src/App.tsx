import { useState, useEffect } from 'react'

interface Car {
  id: number
  make: string 
  model: string
  year: number
}

const App = () => {
  const [cars, setCars] = useState<Car[]>([])
  const [selectedCar, setSelectedCar] = useState<Car | null>(null)
  const [form, setForm] = useState({
    make: "",
    model: "",
    year: ""
  })

  const fetchCars = () => {
    fetch("http://127.0.0.1:8000/cars")
      .then(res => res.json())
      .then(data => setCars(data))
  }

  // Read/get ALL cars
  useEffect(() => {
    fetchCars()
  }, [])

  // Get car by specific id
  const getCarById = (id: number) => {
  fetch(`http://127.0.0.1:8000/car/${id}`)
    .then((response) => response.json())
    .then((data) => setSelectedCar(data))
  }

  const createCar = () => {
    fetch("http://127.0.0.1:8000/car", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        make: form.make,
        model: form.model,
        year: Number(form.year)
      })
    }).then(() => {
      fetchCars()
      setForm({ make: "", model: "", year: "" })
    })
  }

    const updateCar = () => {
    if (!selectedCar) return

    fetch(`http://127.0.0.1:8000/car/${selectedCar.id}`, {
      method: "PUT",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        make: form.make,
        model: form.model,
        year: Number(form.year)
      })
    }).then(() => {
      fetchCars()
      setSelectedCar(null)
      setForm({ make: "", model: "", year: "" })
    })
  }

  const deleteCar = (id: number) => {
    fetch(`http://127.0.0.1:8000/car/${id}`, {
      method: "DELETE"
    }).then(() => {
      setCars(prev => prev.filter(car => car.id !== id))
      if (selectedCar?.id === id) setSelectedCar(null)
    })
  }

  
  return (
    <div>
      <h1>Cars</h1>

      {/* LIST */}
      <ul>
        {cars.map(car => (
          <li key={car.id}>
            {car.make} {car.model} {car.year}
            <button onClick={() => getCarById(car.id)}>Edit</button>
            <button onClick={() => deleteCar(car.id)}>Delete</button>
          </li>
        ))}
      </ul>

      {/* FORM */}
      <h2>{selectedCar ? "Update Car" : "Add Car"}</h2>

      <input
        placeholder="Make"
        value={form.make}
        onChange={e => setForm({ ...form, make: e.target.value })}
      />

      <input
        placeholder="Model"
        value={form.model}
        onChange={e => setForm({ ...form, model: e.target.value })}
      />

      <input
        placeholder="Year"
        value={form.year}
        onChange={e => setForm({ ...form, year: e.target.value })}
      />

      {selectedCar ? (
        <button onClick={updateCar}>Update</button>
      ) : (
        <button onClick={createCar}>Create</button>
      )}
    </div>
  )
}



























































// interface Item {
//   id: number,
//   name: string
// }

// const App = () => {
//   const [items, setItems] = useState<Item[]>([])
//   const [selectedItem, setSeletectedItem] = useState<Item | null>(null)

//   useEffect(() => {
//     fetch("http://127.0.0.1:8000/items")
//     .then((res) => res.json())
//     .then((data) => setItems(data))
//   }, [])

//   const fetchItem = (id: number) => {
//     fetch(`http://127.0.0.1:8000/item/${id}`)
//     .then((res) => res.json())
//     .then((data) => setSeletectedItem(data))
//   }
//   return (
//     <div>
//       <h1>Simple item viewer</h1>
//       <h2>Items</h2>
//       <ul>
//         {items.map((item) => (
//           <li key={item.id}>
//             {item.name}{" "}
//             <button onClick={() => fetchItem(item.id)}>View details</button>
//           </li>
//         ))}
//       </ul>
      
//       {selectedItem && (
//         <div className="selected-item">
//           <h2>Selected item</h2>
//           <p>{selectedItem.id}</p>
//           <p>{selectedItem.name}</p>
//         </div>
//       ) }
//     </div>
//   )
// }

export default App
