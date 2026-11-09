<template>
    <div class="treks-page">
      <header class="page-header">
        <div>
          <p class="eyebrow">TREK MANAGEMENT</p>
          <h1>Manage Treks</h1>
          <p class="subtitle">
            Create trekking events and view all registered treks.
          </p>
        </div>
  
        <button
          type="button"
          class="primary-button"
          @click="showForm = !showForm"
        >
          <i :class="showForm ? 'bi bi-x-lg' : 'bi bi-plus-lg'"></i>
          {{ showForm ? 'Close Form' : 'Add New Trek' }}
        </button>
      </header>
  
      <div v-if="success" class="success-message" role="status">
        <i class="bi bi-check-circle-fill"></i>
        {{ success }}
      </div>
  
      <div v-if="error" class="error-message" role="alert">
        <i class="bi bi-exclamation-circle-fill"></i>
        <span>{{ error }}</span>
        <button type="button" @click="loadTreks">Retry</button>
      </div>
  
      <!-- Create trek form -->
      <section v-if="showForm" class="form-card">
        <div class="section-header">
          <div>
            <h2>Create a New Trek</h2>
            <p>Enter the details of the trekking event.</p>
          </div>
        </div>
  
        <form class="trek-form" @submit.prevent="createTrek">
          <div class="form-grid">
            <div class="form-field">
              <label for="name">Trek Name *</label>
              <input
                id="name"
                v-model.trim="form.name"
                type="text"
                maxlength="100"
                placeholder="e.g. Kedarkantha Trek"
                required
              />
            </div>
  
            <div class="form-field">
              <label for="location">Location *</label>
              <input
                id="location"
                v-model.trim="form.location"
                type="text"
                maxlength="100"
                placeholder="e.g. Uttarakhand"
                required
              />
            </div>
  
            <div class="form-field">
              <label for="difficulty">Difficulty *</label>
              <select id="difficulty" v-model="form.difficulty" required>
                <option value="" disabled>Select difficulty</option>
                <option value="Easy">Easy</option>
                <option value="Moderate">Moderate</option>
                <option value="Hard">Hard</option>
              </select>
            </div>
  
            <div class="form-field">
              <label for="duration">Duration (days) *</label>
              <input
                id="duration"
                v-model.number="form.duration"
                type="number"
                min="1"
                step="1"
                required
              />
            </div>
  
            <div class="form-field">
              <label for="total_slots">Total Slots *</label>
              <input
                id="total_slots"
                v-model.number="form.total_slots"
                type="number"
                min="1"
                step="1"
                required
              />
            </div>
  
            <div class="form-field">
              <label for="slots">Available Slots *</label>
              <input
                id="slots"
                v-model.number="form.available_slots"
                type="number"
                min="1"
                step="1"
                required
              />
            </div>
  
            <div class="form-field">
              <label for="price">Price (₹) *</label>
              <input
                id="price"
                v-model.number="form.price"
                type="number"
                min="0"
                step="0.01"
                placeholder="e.g. 2499"
                required
              />
            </div>
  
            <div class="form-field">
              <label for="start_date">Start Date *</label>
              <input
                id="start_date"
                v-model="form.start_date"
                type="date"
                required
              />
            </div>
  
            <div class="form-field">
              <label for="end_date">End Date *</label>
              <input
                id="end_date"
                v-model="form.end_date"
                type="date"
                :min="form.start_date || undefined"
                required
              />
            </div>
  
            <div class="form-field">
              <label for="image">Image URL or Path</label>
              <input
                id="image"
                v-model.trim="form.image"
                type="text"
                maxlength="200"
                placeholder="Optional image URL or path"
              />
            </div>
  
            <div class="form-field full-width">
              <label for="description">Description</label>
              <textarea
                id="description"
                v-model.trim="form.description"
                rows="3"
                placeholder="Describe the trek, route and requirements"
              ></textarea>
            </div>
          </div>
  
          <p class="form-note">
            New treks will be created with status <strong>OPEN</strong>.
            Staff assignment will be handled in a later step.
          </p>
  
          <div class="form-actions">
            <button
              type="button"
              class="secondary-button"
              :disabled="saving"
              @click="resetForm"
            >
              Clear
            </button>
  
            <button
              type="submit"
              class="primary-button"
              :disabled="saving"
            >
              <i class="bi bi-plus-circle"></i>
              {{ saving ? 'Creating...' : 'Create Trek' }}
            </button>
          </div>
        </form>
      </section>
  
      <!-- Trek list -->
      <section class="list-card">
        <div class="section-header list-header">
          <div>
            <h2>All Treks</h2>
            <p>All trekking events stored in the database.</p>
          </div>
  
          <span class="count-badge">
            {{ loading ? 'Loading...' : `${treks.length} treks` }}
          </span>
        </div>
  
        <div v-if="loading" class="empty-state">
          <i class="bi bi-arrow-repeat loading-icon"></i>
          <p>Loading treks...</p>
        </div>
  
        <div v-else-if="!treks.length && !error" class="empty-state">
          <i class="bi bi-map"></i>
          <h3>No treks found</h3>
          <p>Create your first trek to get started.</p>
  
          <button
            type="button"
            class="primary-button"
            @click="showForm = true"
          >
            <i class="bi bi-plus-lg"></i>
            Add New Trek
          </button>
        </div>
  
        <div v-else-if="treks.length" class="table-wrapper">
          <table class="treks-table">
            <thead>
              <tr>
                <th>Trek</th>
                <th>Location</th>
                <th>Difficulty</th>
                <th>Duration</th>
                <th>Slots (Available / Total)</th>
                <th>Price</th>
                <th>Start Date</th>
                <th>Status</th>
                <th>Actions</th>
              </tr>
            </thead>
  
            <tbody>
              <tr v-for="trek in treks" :key="trek.id">
                <td>
                  <span class="trek-name">{{ trek.name }}</span>
                  <small class="trek-id">ID: {{ trek.id }}</small>
                </td>
  
                <td>{{ trek.location }}</td>
  
                <td>
                  <span
                    class="difficulty-badge"
                    :class="difficultyClass(trek.difficulty)"
                  >
                    {{ trek.difficulty }}
                  </span>
                </td>
  
                <td>{{ formatDuration(trek.duration) }}</td>
  
                <td>
                  {{ trek.available_slots }} / {{ trek.total_slots }}
                </td>
  
                <td>{{ formatPrice(trek.price) }}</td>
  
                <td>{{ formatDate(trek.start_date) }}</td>
  
                <td>
                  <span
                    class="status-badge"
                    :class="statusClass(trek.status)"
                  >
                    {{ trek.status }}
                  </span>
                </td>
                <td>
                <div class="action-buttons">
                    <button
                    type="button"
                    class="btn-edit"
                    @click="editTrek(trek)"
                    >
                    Edit
                    </button>

                    <button
                    type="button"
                    class="btn-delete"
                    @click="deleteTrek(trek)"
                    >
                    Delete
                    </button>
                </div>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </section>
    </div>
  </template>
  
  <script setup>
  import { ref, onMounted } from 'vue'
  import api from '@/services/api'
  
  const treks = ref([])
  const loading = ref(true)
  const saving = ref(false)
  const error = ref('')
  const success = ref('')
  const showForm = ref(false)
  const editingTrekId = ref(null)

  function emptyForm() {
    return {
      name: '',
      location: '',
      difficulty: '',
      duration: 1,
      available_slots: 1,
      total_slots: 1,
      price: 0,
      image: '',
      description: '',
      start_date: '',
      end_date: ''
    }
  }
  
  const form = ref(emptyForm())
  
  async function loadTreks() {
    loading.value = true
    error.value = ''
  
    try {
      const response = await api.get('/admin/treks')
  
      if (!Array.isArray(response.data.treks)) {
        throw new Error('The server returned an invalid trek list.')
      }
  
      treks.value = response.data.treks
    } catch (err) {
      error.value =
        err.response?.data?.message ||
        'Could not load treks. Please check the backend.'
    } finally {
      loading.value = false
    }
  }

function editTrek(trek) {
  error.value = ''
  success.value = ''

  editingTrekId.value = trek.id

  form.value = {
    name: trek.name || '',
    location: trek.location || '',
    difficulty: trek.difficulty || '',
    duration: Number.parseInt(String(trek.duration), 10) || 1,
    available_slots: Number(trek.available_slots),
    total_slots: Number(trek.total_slots),
    price: Number(trek.price),
    image: trek.image || '',
    description: trek.description || '',
    start_date: String(trek.start_date || '').slice(0, 10),
    end_date: String(trek.end_date || '').slice(0, 10)
  }

  showForm.value = true
}
  
  function validateForm() {
    const duration = Number(form.value.duration)
    const available = Number(form.value.available_slots)
    const total = Number(form.value.total_slots)
    const price = Number(form.value.price)
  
    if (!form.value.name || !form.value.location) {
      return 'Trek name and location are required.'
    }
  
    if (!form.value.difficulty) {
      return 'Please select a difficulty.'
    }
  
    if (!Number.isInteger(duration) || duration < 1) {
      return 'Duration must be a positive whole number of days.'
    }
  
    if (!Number.isInteger(total) || total < 1) {
      return 'Total slots must be a positive whole number.'
    }
  
    if (!Number.isInteger(available) || available < 1) {
      return 'Available slots must be a positive whole number.'
    }
  
    if (available > total) {
      return 'Available slots cannot exceed total slots.'
    }
  
    if (!Number.isFinite(price) || price < 0) {
      return 'Price must be a valid non-negative amount.'
    }
  
    if (!form.value.start_date || !form.value.end_date) {
      return 'Start date and end date are required.'
    }
  
    if (form.value.end_date < form.value.start_date) {
      return 'End date cannot be before the start date.'
    }
  
    if (form.value.name.length > 100 || form.value.location.length > 100) {
      return 'Trek name and location must not exceed 100 characters.'
    }
  
    if (form.value.image.length > 200) {
      return 'Image URL or path must not exceed 200 characters.'
    }
  
    return ''
  }
  
  async function createTrek() {
    success.value = ''
    error.value = ''
  
    const validationMessage = validateForm()
  
    if (validationMessage) {
      error.value = validationMessage
      return
    }
  
    saving.value = true
  
    try {
        const payload = {
        name: form.value.name,
        location: form.value.location,
        difficulty: form.value.difficulty,
        duration: form.value.duration,
        available_slots: form.value.available_slots,
        total_slots: form.value.total_slots,
        price: form.value.price,
        image: form.value.image || null,
        description: form.value.description || null,
        start_date: form.value.start_date,
        end_date: form.value.end_date
        }

        const response = editingTrekId.value
        ? await api.put(
            `/admin/treks/${editingTrekId.value}`,
            payload
            )
        : await api.post('/admin/treks', payload)

        success.value = response.data.message || 'Trek saved successfully.'

        form.value = emptyForm()
        editingTrekId.value = null
        showForm.value = false

        await loadTreks()

    } catch (err) {
      error.value =
        err.response?.data?.message ||
        'Could not create the trek. Please try again.'
    } finally {
      saving.value = false
    }
  }

async function deleteTrek(trek) {
  const confirmed = window.confirm(
    `Are you sure you want to delete "${trek.name}"?`
  )

  if (!confirmed) return

  error.value = ''
  success.value = ''

  try {
    const response = await api.delete(
      `/admin/treks/${trek.id}`
    )

    success.value =
      response.data.message || 'Trek deleted successfully.'

    await loadTreks()

  } catch (err) {
    error.value =
      err.response?.data?.message ||
      'Could not delete the trek. Please try again.'
  }
}
  
  function resetForm() {
    form.value = emptyForm()
    error.value = ''
    success.value = ''
  }
  
  function formatDate(value) {
    if (!value) return '—'
  
    const parts = String(value).slice(0, 10).split('-')
  
    if (parts.length !== 3) return value
  
    return `${parts[2]}/${parts[1]}/${parts[0]}`
  }
  
  function formatDuration(value) {
    if (value === null || value === undefined || value === '') {
      return '—'
    }
  
    const duration = String(value).trim()
  
    return /days?$/i.test(duration)
      ? duration
      : `${duration} ${duration === '1' ? 'day' : 'days'}`
  }
  
  function formatPrice(value) {
    const price = Number(value)
  
    if (!Number.isFinite(price)) return '—'
  
    return `₹${price.toLocaleString('en-IN', {
      minimumFractionDigits: 0,
      maximumFractionDigits: 2
    })}`
  }
  
  function difficultyClass(value) {
    return String(value || '').toLowerCase()
  }
  
  function statusClass(value) {
    return String(value || '').toLowerCase().replaceAll(' ', '-')
  }
  
  onMounted(loadTreks)
  </script>
  
  <style scoped>
  .treks-page {
    min-height: 100%;
    padding: 32px;
    background: #f8fafc;
  }
  
  .page-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 20px;
    margin-bottom: 28px;
  }
  
  .eyebrow {
    margin: 0 0 8px;
    color: #16a34a;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 1.4px;
  }
  
  .page-header h1 {
    margin: 0;
    color: #111827;
    font-size: 30px;
    font-weight: 750;
  }
  
  .subtitle {
    margin: 9px 0 0;
    color: #6b7280;
    font-size: 14px;
  }
  
  .primary-button,
  .secondary-button {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 9px;
    padding: 11px 16px;
    border-radius: 9px;
    font: inherit;
    font-size: 14px;
    font-weight: 600;
    cursor: pointer;
    transition: 0.2s ease;
  }
  
  .primary-button {
    border: 1px solid #22c55e;
    background: #22c55e;
    color: #fff;
  }
  
  .primary-button:hover:not(:disabled) {
    background: #16a34a;
    border-color: #16a34a;
  }
  
  .secondary-button {
    border: 1px solid #d1d5db;
    background: #fff;
    color: #374151;
  }
  
  .secondary-button:hover:not(:disabled) {
    background: #f3f4f6;
  }
  
  button:disabled {
    opacity: 0.6;
    cursor: not-allowed;
  }
  
  .form-card,
  .list-card {
    margin-bottom: 25px;
    padding: 25px;
    border: 1px solid #e5e7eb;
    border-radius: 15px;
    background: #fff;
    box-shadow: 0 5px 18px rgba(15, 23, 42, 0.04);
  }
  
  .section-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 15px;
    margin-bottom: 24px;
  }
  
  .section-header h2 {
    margin: 0;
    color: #111827;
    font-size: 19px;
    font-weight: 700;
  }
  
  .section-header p {
    margin: 7px 0 0;
    color: #6b7280;
    font-size: 13px;
  }
  
  .form-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 20px;
  }
  
  .form-field {
    display: flex;
    flex-direction: column;
    gap: 8px;
  }
  
  .full-width {
    grid-column: 1 / -1;
  }
  
  .form-field label {
    color: #374151;
    font-size: 13px;
    font-weight: 600;
  }
  
  .form-field input,
  .form-field select,
  .form-field textarea {
    width: 100%;
    box-sizing: border-box;
    min-height: 44px;
    padding: 10px 12px;
    border: 1px solid #d1d5db;
    border-radius: 8px;
    background: #fff;
    color: #111827;
    font: inherit;
    font-size: 14px;
  }
  
  .form-field textarea {
    resize: vertical;
  }
  
  .form-field input:focus,
  .form-field select:focus,
  .form-field textarea:focus {
    outline: 2px solid rgba(34, 197, 94, 0.2);
    border-color: #22c55e;
  }
  
  .form-note {
    margin: 22px 0 0;
    color: #6b7280;
    font-size: 13px;
    line-height: 1.6;
  }
  
  .form-actions {
    display: flex;
    justify-content: flex-end;
    gap: 12px;
    margin-top: 24px;
  }
  
  .success-message,
  .error-message {
    display: flex;
    align-items: center;
    gap: 10px;
    margin-bottom: 20px;
    padding: 13px 15px;
    border-radius: 9px;
    font-size: 14px;
  }
  
  .success-message {
    border: 1px solid #bbf7d0;
    background: #f0fdf4;
    color: #166534;
  }
  
  .error-message {
    border: 1px solid #fecaca;
    background: #fef2f2;
    color: #b91c1c;
  }
  
  .error-message span {
    flex: 1;
  }
  
  .error-message button {
    padding: 6px 10px;
    border: 1px solid #fecaca;
    border-radius: 6px;
    background: #fff;
    color: #991b1b;
    cursor: pointer;
  }
  
  .list-header {
    margin-bottom: 22px;
  }
  
  .count-badge {
    padding: 7px 12px;
    border-radius: 20px;
    background: #f3f4f6;
    color: #4b5563;
    font-size: 12px;
    font-weight: 600;
  }
  
  .table-wrapper {
    overflow-x: auto;
  }
  
  .treks-table {
    width: 100%;
    border-collapse: collapse;
    white-space: nowrap;
  }
  
  .treks-table th {
    padding: 13px 15px;
    border-bottom: 1px solid #e5e7eb;
    background: #f9fafb;
    color: #6b7280;
    text-align: left;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.5px;
    text-transform: uppercase;
  }
  
  .treks-table td {
    padding: 17px 15px;
    border-bottom: 1px solid #f1f5f9;
    color: #4b5563;
    font-size: 13px;
  }
  
  .treks-table tbody tr:hover {
    background: #f9fafb;
  }
  
  .treks-table tbody tr:last-child td {
    border-bottom: none;
  }
  
  .trek-name {
    display: block;
    color: #111827;
    font-weight: 650;
  }
  
  .trek-id {
    display: block;
    margin-top: 5px;
    color: #9ca3af;
    font-size: 11px;
  }
  
  .difficulty-badge,
  .status-badge {
    display: inline-flex;
    align-items: center;
    padding: 5px 9px;
    border-radius: 20px;
    font-size: 11px;
    font-weight: 650;
  }
  
  .difficulty-badge.easy,
  .status-badge.open,
  .status-badge.approved {
    background: #dcfce7;
    color: #166534;
  }
  
  .difficulty-badge.moderate,
  .status-badge.pending {
    background: #fef3c7;
    color: #92400e;
  }
  
  .difficulty-badge.hard {
    background: #fee2e2;
    color: #991b1b;
  }
  
  .status-badge.closed {
    background: #f3f4f6;
    color: #4b5563;
  }
  
  .status-badge.completed {
    background: #dbeafe;
    color: #1d4ed8;
  }
  
  .status-badge.started {
    background: #ffedd5;
    color: #9a3412;
  }
  
  .empty-state {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    min-height: 220px;
    padding: 30px;
    color: #9ca3af;
    text-align: center;
  }
  
  .empty-state > i {
    margin-bottom: 15px;
    font-size: 32px;
  }
  
  .empty-state h3 {
    margin: 0 0 8px;
    color: #374151;
    font-size: 17px;
  }
  
  .empty-state p {
    margin: 0 0 18px;
    font-size: 13px;
  }
  
  .loading-icon {
    animation: spin 1s linear infinite;
  }
  
  @keyframes spin {
    to {
      transform: rotate(360deg);
    }
  }
  
  @media (max-width: 800px) {
    .treks-page {
      padding: 22px 16px;
    }
  
    .form-grid {
      grid-template-columns: 1fr;
    }
  
    .full-width {
      grid-column: auto;
    }
  
    .form-card,
    .list-card {
      padding: 18px;
    }
  }
  .action-buttons {
  display: flex;
  align-items: center;
  gap: 8px;
}

.btn-edit,
.btn-delete {
  border: none;
  border-radius: 6px;
  padding: 7px 12px;
  cursor: pointer;
  font: inherit;
  font-size: 13px;
}

.btn-edit {
  background: #e8f1ff;
  color: #2457a7;
}

.btn-delete {
  background: #feecec;
  color: #b42318;
}

.btn-edit:hover {
  background: #d6e6ff;
}

.btn-delete:hover {
  background: #fbd5d5;
}
</style>