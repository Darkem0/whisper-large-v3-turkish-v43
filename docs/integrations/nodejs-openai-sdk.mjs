import { readFile } from 'node:fs/promises'
import { basename } from 'node:path'

const file = process.argv[2]
if (!file) throw new Error('Usage: node nodejs-openai-sdk.mjs audio.wav')
const api = (process.env.WHISPER_API_BASE ?? 'http://127.0.0.1:8000/v1').replace(/\/$/, '')
const form = new FormData()
form.set('file', new Blob([await readFile(file)]), basename(file))
form.set('model', 'whisper-tr-large-v3-v43')
form.set('language', 'tr')
const response = await fetch(`${api}/audio/transcriptions`, { method: 'POST', body: form })
if (!response.ok) throw new Error(`Transcription HTTP ${response.status}: ${await response.text()}`)
console.log((await response.json()).text)
