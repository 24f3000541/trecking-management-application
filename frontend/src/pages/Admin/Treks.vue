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
          You can assign or change staff members after creating the trek.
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
            {{ saving ? (editingTrekId ? 'Updating...' : 'Creating...') : (editingTrekId ? 'Update Trek' : 'Create Trek') }}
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
              <th>Assigned Staff</th>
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

              <!-- Assigned Staff -->
              <td>
                <div class="assigned-staff">
                  <span
                    v-if="trek.assigned_staff_id"
                    class="staff-name"
                  >
                    <i class="bi bi-person-check-fill"></i>
                    {{ getStaffName(trek.assigned_staff_id) }}
                  </span>

                  <span v-else class="unassigned-label">
                    Not Assigned
                  </span>

                  <button
                    type="button"
                    class="btn-assign"
                    @click="openAssignModal(trek)"
                  >
                    <i class="bi bi-person-plus"></i>
                    {{ trek.assigned_staff_id ? 'Change' : 'Assign' }}
                  </button>
                </div>
              </td>

              <!-- Actions -->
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

    <!-- Staff assignment modal -->
    <div
      v-if="showAssignModal"
      class="assign-modal-overlay"
      @click.self="showAssignModal = false"
    >
      <section class="assign-modal" role="dialog" aria-modal="true" aria-labelledby="assign-modal-title">
        <header class="assign-modal-header">
          <div>
            <p class="modal-eyebrow">STAFF ALLOCATION</p>
            <h2 id="assign-modal-title">Assign trek coordinator</h2>
            <p>Choose an active staff member who is free for the full trek period.</p>
          </div>
          <button
            type="button"
            class="modal-close"
            :disabled="assigning"
            @click="showAssignModal = false"
            aria-label="Close assignment window"
          >
            <i class="bi bi-x-lg"></i>
          </button>
        </header>

        <div class="assign-modal-body">
          <div v-if="selectedTrek" class="selected-trek-info">
            <div class="trek-context-icon"><i class="bi bi-geo-alt-fill"></i></div>
            <div class="trek-context-main">
              <span class="context-label">TREK TO BE ASSIGNED</span>
              <strong>{{ selectedTrek.name }}</strong>
              <span>{{ selectedTrek.location }}</span>
            </div>
            <div class="trek-context-dates">
              <span class="context-label">SCHEDULE</span>
              <strong>{{ formatDate(selectedTrek.start_date) }}</strong>
              <span>to {{ formatDate(selectedTrek.end_date) }}</span>
            </div>
          </div>

          <div class="staff-list-heading">
            <div>
              <h3>Choose staff member</h3>
              <p>Availability is checked against the trek dates above.</p>
            </div>
            <div v-if="!loadingStaffOptions && !staffOptionsError" class="availability-summary">
              <span class="available-dot"></span>
              {{ staffOptions.filter(member => member.is_available).length }} available
              <span class="summary-separator">·</span>
              {{ staffOptions.filter(member => !member.is_available).length }} busy
            </div>
          </div>

          <div v-if="loadingStaffOptions" class="staff-options-state">
            <i class="bi bi-arrow-repeat loading-icon"></i>
            <span>Checking staff schedules...</span>
          </div>

          <div v-else-if="staffOptionsError" class="staff-options-error">
            <i class="bi bi-exclamation-triangle"></i>
            <span>{{ staffOptionsError }}</span>
            <button type="button" @click="openAssignModal(selectedTrek)">Retry</button>
          </div>

          <div v-else-if="staffOptions.length" class="staff-options-grid">
            <button
              v-for="staff in staffOptions"
              :key="staff.id"
              type="button"
              class="staff-option-card"
              :class="{
                'is-selected': selectedStaffId === String(staff.id),
                'is-unavailable': !staff.is_available
              }"
              :disabled="!staff.is_available || assigning"
              :aria-pressed="selectedStaffId === String(staff.id)"
              @click="selectedStaffId = String(staff.id)"
            >
              <div class="staff-card-top">
                <div class="staff-avatar"><i class="bi bi-person-fill"></i></div>
                <span class="availability-pill" :class="staff.is_available ? 'available' : 'busy'">
                  <i :class="staff.is_available ? 'bi bi-check-circle-fill' : 'bi bi-calendar-x-fill'"></i>
                  {{ staff.is_available ? 'Available' : 'Busy on these dates' }}
                </span>
                <span v-if="selectedStaffId === String(staff.id)" class="selected-check">
                  <i class="bi bi-check-lg"></i>
                </span>
              </div>

              <div class="staff-profile-details">
                <h4>{{ staff.username }}</h4>
                <p><i class="bi bi-envelope"></i>{{ staff.email || 'Email not provided' }}</p>
                <p><i class="bi bi-telephone"></i>{{ staff.phone || 'Phone not provided' }}</p>
              </div>

              <div class="staff-schedule">
                <div class="schedule-heading">
                  <i class="bi bi-calendar3"></i>
                  <span>Other scheduled treks</span>
                  <strong>{{ staff.scheduled_treks.length }}</strong>
                </div>
                <p v-if="!staff.scheduled_treks.length" class="no-schedule">
                  No upcoming or ongoing trek assignments.
                </p>
                <div
                  v-for="scheduledTrek in staff.scheduled_treks"
                  :key="scheduledTrek.id"
                  class="schedule-item"
                  :class="{ 'schedule-conflict': scheduledTrek.is_conflict }"
                >
                  <div>
                    <strong>{{ scheduledTrek.name }}</strong>
                    <span>{{ formatDate(scheduledTrek.start_date) }} – {{ formatDate(scheduledTrek.end_date) }}</span>
                  </div>
                  <span v-if="scheduledTrek.is_conflict" class="conflict-label">Date conflict</span>
                </div>
              </div>
            </button>
          </div>

          <div v-else class="staff-options-state empty-staff-state">
            <i class="bi bi-people"></i>
            <strong>No active staff members found</strong>
            <span>Add or activate staff members before assigning this trek.</span>
          </div>

          <button
            v-if="selectedTrek?.assigned_staff_id"
            type="button"
            class="unassign-option"
            :class="{ 'is-selected': selectedStaffId === '' }"
            :disabled="assigning || loadingStaffOptions"
            @click="selectedStaffId = ''"
          >
            <i class="bi bi-person-dash"></i>
            Remove the current staff assignment
          </button>
        </div>

        <footer class="assign-modal-footer">
          <button
            type="button"
            class="modal-cancel"
            :disabled="assigning"
            @click="showAssignModal = false"
          >Cancel</button>
          <button
            type="button"
            class="modal-save"
            :disabled="assigning || loadingStaffOptions || !!staffOptionsError || (!selectedStaffId && !selectedTrek?.assigned_staff_id)"
            @click="assignStaff"
          >
            <i class="bi bi-check2-circle"></i>
            {{ assigning ? 'Saving assignment...' : 'Save assignment' }}
          </button>
        </footer>
      </section>
    </div>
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
const staffMembers = ref([])
const showAssignModal = ref(false)
const selectedTrek = ref(null)
const selectedStaffId = ref('')
const assigning = ref(false)
const staffOptions = ref([])
const loadingStaffOptions = ref(false)
const staffOptionsError = ref('')

const fetchStaff = async () => {
try {
  const response = await api.get('/admin/staff')

  // The API may return an array directly or { staff: [...] }.
  const staffList = Array.isArray(response.data)
    ? response.data
    : response.data.staff || []

  staffMembers.value = staffList.filter(staff => staff.is_active)
} catch (err) {
  console.error('Error fetching staff:', err)
  error.value =
    err.response?.data?.message ||
    'Could not load staff members.'
}
}

const openAssignModal = async (trek) => {
if (!trek) return

selectedTrek.value = trek
selectedStaffId.value = trek.assigned_staff_id != null
  ? String(trek.assigned_staff_id)
  : ''
staffOptions.value = []
staffOptionsError.value = ''
showAssignModal.value = true
loadingStaffOptions.value = true

try {
  const response = await api.get(`/admin/treks/${trek.id}/staff-options`)
  staffOptions.value = response.data.staff || []
} catch (err) {
  staffOptionsError.value =
    err.response?.data?.message ||
    'Could not load staff availability. Please try again.'
} finally {
  loadingStaffOptions.value = false
}
}

function getStaffName(staffId) {
const staff = staffMembers.value.find(
  member => String(member.id) === String(staffId)
)

return staff ? staff.username : 'Staff assigned'
}

const assignStaff = async () => {
if (!selectedTrek.value) return

// UI guard only. The backend performs the authoritative conflict check too.
const chosenStaff = staffOptions.value.find(
  staff => String(staff.id) === String(selectedStaffId.value)
)

if (chosenStaff && !chosenStaff.is_available) {
  staffOptionsError.value = 'This staff member already has a trek during the selected dates.'
  return
}

assigning.value = true
error.value = ''
success.value = ''

try {
  const response = await api.put(
    `/admin/treks/${selectedTrek.value.id}/assign-staff`,
    {
      staff_id: selectedStaffId.value ? Number(selectedStaffId.value) : null
    }
  )

  success.value = response.data.message || 'Staff assignment updated successfully.'
  showAssignModal.value = false
  selectedTrek.value = null
  staffOptions.value = []
  await loadTreks()
} catch (err) {
  // 409 means the schedule changed or another admin assigned the staff meanwhile.
  if (err.response?.status === 409) {
    staffOptionsError.value =
      err.response?.data?.message || 'This staff member is no longer available for these dates.'
  } else {
    staffOptionsError.value =
      err.response?.data?.message || 'Could not update staff assignment.'
  }
} finally {
  assigning.value = false
}
}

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

onMounted(() => {
  loadTreks()
  fetchStaff()
})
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


/* =================================
 ASSIGNED STAFF TABLE COLUMN
================================= */

.assigned-staff {
display: flex;
flex-direction: column;
align-items: flex-start;
gap: 8px;
min-width: 125px;
}

.staff-name {
display: inline-flex;
align-items: center;
gap: 6px;
color: #166534;
font-size: 12px;
font-weight: 650;
}

.staff-name i {
font-size: 14px;
}

.unassigned-label {
color: #9ca3af;
font-size: 12px;
font-weight: 500;
}

.btn-assign {
display: inline-flex;
align-items: center;
justify-content: center;
gap: 6px;
padding: 6px 10px;
border: 1px solid #bbf7d0;
border-radius: 6px;
background: #f0fdf4;
color: #15803d;
font: inherit;
font-size: 12px;
font-weight: 650;
cursor: pointer;
transition: 0.2s ease;
}

.btn-assign:hover {
background: #dcfce7;
border-color: #86efac;
}

/* =================================
 ASSIGN STAFF MODAL
================================= */

.assign-modal-overlay {
position: fixed;
inset: 0;
z-index: 1050;
display: flex;
align-items: center;
justify-content: center;
padding: 20px;
background: rgba(15, 23, 42, 0.55);
backdrop-filter: blur(3px);
}

.assign-modal {
width: 100%;
max-width: 920px;
max-height: 92vh;
overflow: hidden;
display: flex;
flex-direction: column;
border: 1px solid #e5e7eb;
border-radius: 15px;
background: #ffffff;
box-shadow: 0 20px 60px rgba(15, 23, 42, 0.2);
animation: modal-appear 0.2s ease-out;
}

@keyframes modal-appear {
from {
  opacity: 0;
  transform: translateY(12px);
}
to {
  opacity: 1;
  transform: translateY(0);
}
}

.assign-modal-header {
display: flex;
align-items: flex-start;
justify-content: space-between;
gap: 15px;
padding: 23px 25px;
border-bottom: 1px solid #f1f5f9;
background: #f9fafb;
}

.assign-modal-header h2 {
margin: 0;
color: #111827;
font-size: 19px;
font-weight: 700;
}

.assign-modal-header p {
margin: 6px 0 0;
color: #6b7280;
font-size: 13px;
}

.modal-close {
display: flex;
align-items: center;
justify-content: center;
width: 32px;
height: 32px;
border: none;
border-radius: 7px;
background: #f3f4f6;
color: #6b7280;
cursor: pointer;
transition: 0.2s ease;
}

.modal-close:hover {
background: #e5e7eb;
color: #111827;
}

.assign-modal-body {
padding: 25px;
}

.selected-trek-info {
display: flex;
align-items: center;
gap: 14px;
margin-bottom: 25px;
padding: 15px;
border: 1px solid #dcfce7;
border-radius: 10px;
background: #f0fdf4;
}

.selected-trek-info > i {
display: flex;
align-items: center;
justify-content: center;
width: 40px;
height: 40px;
border-radius: 9px;
background: #dcfce7;
color: #15803d;
font-size: 18px;
}

.selected-trek-info div {
display: flex;
flex-direction: column;
gap: 3px;
}

.selected-trek-info small {
color: #6b7280;
font-size: 11px;
}

.selected-trek-info strong {
color: #111827;
font-size: 14px;
}

.selected-trek-info span {
color: #6b7280;
font-size: 12px;
}

.assign-form-field {
display: flex;
flex-direction: column;
gap: 9px;
}

.assign-form-field label {
color: #374151;
font-size: 13px;
font-weight: 650;
}

.assign-form-field select {
width: 100%;
min-height: 45px;
padding: 10px 12px;
border: 1px solid #d1d5db;
border-radius: 8px;
background: #ffffff;
color: #111827;
font: inherit;
font-size: 13px;
}

.assign-form-field select:focus {
outline: 2px solid rgba(34, 197, 94, 0.2);
border-color: #22c55e;
}

.assign-form-field small {
color: #9ca3af;
font-size: 11px;
}

.no-staff-message {
margin: 5px 0 0;
color: #b45309;
font-size: 12px;
line-height: 1.5;
}

.assign-modal-footer {
display: flex;
justify-content: flex-end;
gap: 10px;
padding: 17px 25px;
border-top: 1px solid #f1f5f9;
background: #fafafa;
}

.modal-cancel,
.modal-save {
display: inline-flex;
align-items: center;
justify-content: center;
gap: 7px;
padding: 10px 15px;
border-radius: 7px;
font: inherit;
font-size: 13px;
font-weight: 650;
cursor: pointer;
transition: 0.2s ease;
}

.modal-cancel {
border: 1px solid #d1d5db;
background: #ffffff;
color: #374151;
}

.modal-cancel:hover {
background: #f3f4f6;
}

.modal-save {
border: 1px solid #22c55e;
background: #22c55e;
color: #ffffff;
}

.modal-save:hover:not(:disabled) {
border-color: #16a34a;
background: #16a34a;
}

.modal-cancel:disabled,
.modal-save:disabled,
.modal-close:disabled {
opacity: 0.6;
cursor: not-allowed;
}

@media (max-width: 576px) {
.assign-modal-header,
.assign-modal-body {
  padding: 18px;
}

.assign-modal-footer {
  padding: 14px 18px;
}
}


/* Improved staff allocation panel */
.assign-modal-body {
overflow-y: auto;
min-height: 0;
}

.modal-eyebrow {
margin: 0 0 6px !important;
color: #16a34a !important;
font-size: 10px !important;
font-weight: 800;
letter-spacing: 1.2px;
}

.selected-trek-info {
display: flex;
align-items: center;
gap: 16px;
margin-bottom: 24px;
padding: 16px 18px;
border: 1px solid #dcfce7;
border-radius: 12px;
background: #f7fef9;
}

.trek-context-icon,
.staff-avatar {
display: flex;
align-items: center;
justify-content: center;
flex: 0 0 auto;
width: 42px;
height: 42px;
border-radius: 11px;
background: #dcfce7;
color: #15803d;
font-size: 19px;
}

.trek-context-main,
.trek-context-dates {
display: flex;
flex-direction: column;
gap: 3px;
}

.trek-context-main { flex: 1; min-width: 0; }
.context-label {
color: #64748b;
font-size: 10px;
font-weight: 750;
letter-spacing: .7px;
}
.trek-context-main strong,
.trek-context-dates strong { color: #111827; font-size: 14px; }
.trek-context-main > span:last-child,
.trek-context-dates > span:last-child { color: #64748b; font-size: 12px; }
.trek-context-dates { min-width: 150px; padding-left: 20px; border-left: 1px solid #d1fae5; }

.staff-list-heading {
display: flex;
justify-content: space-between;
align-items: flex-end;
gap: 12px;
margin-bottom: 14px;
}
.staff-list-heading h3 { margin: 0; color: #111827; font-size: 15px; font-weight: 750; }
.staff-list-heading p { margin: 4px 0 0; color: #64748b; font-size: 12px; }
.availability-summary { color: #64748b; font-size: 12px; white-space: nowrap; }
.available-dot { display: inline-block; width: 8px; height: 8px; margin-right: 4px; border-radius: 50%; background: #16a34a; }
.summary-separator { margin: 0 5px; color: #cbd5e1; }

.staff-options-grid {
display: grid;
grid-template-columns: repeat(2, minmax(0, 1fr));
gap: 13px;
}
.staff-option-card {
position: relative;
display: block;
width: 100%;
padding: 15px;
border: 1px solid #e2e8f0;
border-radius: 12px;
background: #fff;
color: inherit;
text-align: left;
cursor: pointer;
transition: border-color .15s ease, box-shadow .15s ease, background .15s ease;
}
.staff-option-card:hover:not(:disabled) { border-color: #86efac; box-shadow: 0 4px 14px rgba(15, 23, 42, .06); }
.staff-option-card.is-selected { border: 2px solid #16a34a; padding: 14px; background: #f7fef9; }
.staff-option-card.is-unavailable { background: #f8fafc; cursor: not-allowed; opacity: .88; }
.staff-card-top { display: flex; align-items: center; gap: 10px; min-height: 42px; }
.staff-avatar { width: 38px; height: 38px; border-radius: 50%; background: #eff6ff; color: #2563eb; }
.availability-pill { display: inline-flex; align-items: center; gap: 5px; padding: 5px 8px; border-radius: 20px; font-size: 10px; font-weight: 750; }
.availability-pill.available { background: #dcfce7; color: #166534; }
.availability-pill.busy { background: #fee2e2; color: #991b1b; }
.selected-check { display: flex; align-items: center; justify-content: center; width: 22px; height: 22px; margin-left: auto; border-radius: 50%; background: #16a34a; color: #fff; }
.staff-profile-details { padding: 10px 0 11px; border-bottom: 1px solid #f1f5f9; }
.staff-profile-details h4 { margin: 0 0 7px; color: #111827; font-size: 14px; font-weight: 750; }
.staff-profile-details p { display: flex; align-items: center; gap: 7px; margin: 4px 0; color: #64748b; font-size: 11px; overflow-wrap: anywhere; }
.staff-profile-details p i { width: 13px; color: #94a3b8; }
.staff-schedule { padding-top: 10px; }
.schedule-heading { display: flex; align-items: center; gap: 6px; color: #475569; font-size: 11px; font-weight: 700; }
.schedule-heading strong { display: inline-flex; align-items: center; justify-content: center; min-width: 19px; height: 19px; margin-left: auto; padding: 0 5px; border-radius: 10px; background: #f1f5f9; color: #475569; font-size: 10px; }
.no-schedule { margin: 8px 0 0; color: #94a3b8; font-size: 11px; }
.schedule-item { display: flex; align-items: center; justify-content: space-between; gap: 8px; margin-top: 7px; padding: 7px 8px; border-radius: 7px; background: #f8fafc; }
.schedule-item > div { display: flex; flex-direction: column; gap: 3px; min-width: 0; }
.schedule-item strong { overflow: hidden; color: #475569; font-size: 10px; text-overflow: ellipsis; white-space: nowrap; }
.schedule-item span { color: #64748b; font-size: 10px; }
.schedule-item.schedule-conflict { background: #fff1f2; }
.schedule-item.schedule-conflict strong,
.schedule-item.schedule-conflict span { color: #9f1239; }
.conflict-label { flex: 0 0 auto; font-weight: 750; }
.staff-options-state { display: flex; align-items: center; justify-content: center; flex-direction: column; gap: 9px; min-height: 150px; color: #64748b; font-size: 13px; text-align: center; }
.staff-options-state > i { font-size: 25px; }
.empty-staff-state strong { color: #334155; font-size: 14px; }
.empty-staff-state span { font-size: 12px; }
.staff-options-error { display: flex; align-items: center; gap: 9px; padding: 12px; border: 1px solid #fecaca; border-radius: 8px; background: #fef2f2; color: #b91c1c; font-size: 12px; }
.staff-options-error span { flex: 1; }
.staff-options-error button { border: 1px solid #fca5a5; border-radius: 6px; padding: 5px 9px; background: #fff; color: #991b1b; cursor: pointer; }
.unassign-option { display: inline-flex; align-items: center; gap: 8px; margin-top: 15px; padding: 9px 11px; border: 1px dashed #cbd5e1; border-radius: 8px; background: #fff; color: #64748b; font-size: 11px; cursor: pointer; }
.unassign-option.is-selected { border-color: #16a34a; background: #f0fdf4; color: #166534; }

@media (max-width: 700px) {
.assign-modal-overlay { padding: 9px; }
.assign-modal { max-height: 96vh; }
.assign-modal-header, .assign-modal-body { padding: 16px; }
.staff-options-grid { grid-template-columns: 1fr; }
.selected-trek-info { align-items: flex-start; flex-wrap: wrap; }
.trek-context-dates { min-width: 100%; margin-left: 58px; padding: 0; border: 0; }
.staff-list-heading { align-items: flex-start; flex-direction: column; }
}

</style>