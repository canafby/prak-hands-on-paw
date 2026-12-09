import { useEffect, useState } from 'react'
import { KoleksiContext } from './koleksiContext.js'

const API = 'http://127.0.0.1:8000/items'

export function KoleksiProvider({ children }) {
  const [items, setItems] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  const muat = async () => {
    try {
      const res = await fetch(API)
      if (!res.ok) throw new Error('Gagal mengambil data')
      setItems(await res.json())
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    muat()
  }, [])

  const tambah = async (item) => {
    const res = await fetch(API, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(item)
    })
    if (!res.ok) throw new Error('Gagal menambahkan item')
    await muat()
  }

  const hapus = async (id) => {
    const res = await fetch(`${API}/${id}`, { method: 'DELETE' })
    if (!res.ok) throw new Error('Gagal menghapus item')
    await muat()
  }

  return (
    <KoleksiContext.Provider value={{ items, loading, error, tambah, hapus }}>
      {children}
    </KoleksiContext.Provider>
  )
}