<template>
    <div class="manage-treks-page">
  
      <!-- Page Header -->
      <header class="page-header">
        <div>
          <p class="eyebrow">STAFF WORKSPACE</p>
          <h1>Manage Assigned Treks</h1>
          <p class="subtitle">
            Update trek availability and manage trekking progress.
          </p>
        </div>
  
        <button
          type="button"
          class="refresh-button"
          :disabled="loading"
          @click="loadTreks"
        >
          <i class="bi bi-arrow-clockwise"></i>
          Refresh
        </button>
      </header>
  
  
      <!-- Success Message -->
      <div v-if="success" class="success-message" role="status">
        <i class="bi bi-check-circle-fill"></i>
        {{ success }}
      </div>
  
  
      <!-- Error Message -->
      <div v-if="error" class="error-message" role="alert">
        <i class="bi bi-exclamation-circle-fill"></i>
        <span>{{ error }}</span>
  
        <button type="button" @click="loadTreks">
          Retry
        </button>
      </div>
  
  
      <!-- Statistics -->
      <section class="stats-grid">
  
        <div class="stat-card">
          <div class="stat-icon total-icon">
            <i class="bi bi-map-fill"></i>
          </div>
  
          <div>
            <h2>{{ summary.total }}</h2>
            <p>Assigned Treks</p>
          </div>
        </div>
  
  
        <div class="stat-card">
          <div class="stat-icon open-icon">
            <i class="bi bi-unlock-fill"></i>
          </div>
  
          <div>
            <h2>{{ summary.open }}</h2>
            <p>Open Treks</p>
          </div>
        </div>
  
  
        <div class="stat-card">
          <div class="stat-icon started-icon">
            <i class="bi bi-play-circle-fill"></i>
          </div>
  
          <div>
            <h2>{{ summary.started }}</h2>
            <p>Started Treks</p>
          </div>
        </div>
  
  
        <div class="stat-card">
          <div class="stat-icon completed-icon">
            <i class="bi bi-check-circle-fill"></i>
          </div>
  
          <div>
            <h2>{{ summary.completed }}</h2>
            <p>Completed Treks</p>
          </div>
        </div>
  
      </section>
  
  
      <!-- Search and Filters -->
      <section class="list-card">
  
        <div class="section-header">
          <div>
            <h2>Your Assigned Treks</h2>
            <p>
              Only treks assigned to your staff account are displayed.
            </p>
          </div>
  
          <span class="count-badge">
            {{ filteredTreks.length }} treks
          </span>
        </div>
  
  
        <div class="filter-bar">
  
          <div class="search-box">
            <i class="bi bi-search"></i>
  
            <input
              v-model.trim="searchInput"
              type="text"
              placeholder="Search by trek name or location..."
            />
          </div>
  
          <select
            v-model="statusFilter"
            class="status-filter"
          >
            <option value="">All Statuses</option>
            <option value="OPEN">Open</option>
            <option value="CLOSED">Closed</option>
            <option value="STARTED">Started</option>
            <option value="COMPLETED">Completed</option>
          </select>
  
          <button
            v-if="searchInput || statusFilter"
            type="button"
            class="clear-button"
            @click="clearFilters"
          >
            Clear
          </button>
  
        </div>
  
  
        <!-- Loading State -->
        <div v-if="loading" class="empty-state">
          <i class="bi bi-arrow-repeat loading-icon"></i>
          <p>Loading your assigned treks...</p>
        </div>
  
  
        <!-- No Assigned Treks -->
        <div
          v-else-if="!treks.length && !error"
          class="empty-state"
        >
          <i class="bi bi-map"></i>
          <h3>No treks assigned</h3>
          <p>
            Treks assigned to your account will appear here.
          </p>
        </div>
  
  
        <!-- No Search Results -->
        <div
          v-else-if="!filteredTreks.length"
          class="empty-state"
        >
          <i class="bi bi-search"></i>
          <h3>No matching treks</h3>
          <p>
            Try changing your search or status filter.
          </p>
        </div>
  
  
        <!-- Trek Table -->
        <div
          v-else
          class="table-wrapper"
        >
  
          <table class="treks-table">
  
            <thead>
              <tr>
                <th>Trek</th>
                <th>Location</th>
                <th>Dates</th>
                <th>Participants</th>
                <th>Available Slots</th>
                <th>Status</th>
                <th>Action</th>
              </tr>
            </thead>
  
  
            <tbody>
  
              <tr
                v-for="trek in filteredTreks"
                :key="trek.id"
              >
  
                <!-- Trek Name -->
                <td>
                  <div class="trek-name-cell">
                    <strong>{{ trek.name }}</strong>
                    <small>Trek ID: #{{ trek.id }}</small>
                  </div>
                </td>
  
  
                <!-- Location -->
                <td>
                  <span class="location-text">
                    <i class="bi bi-geo-alt"></i>
                    {{ trek.location }}
                  </span>
  
                  <small class="difficulty-text">
                    {{ trek.difficulty }}
                  </small>
                </td>
  
  
                <!-- Dates -->
                <td>
                  <div class="date-cell">
                    <span>{{ formatDate(trek.start_date) }}</span>
                    <small>to {{ formatDate(trek.end_date) }}</small>
                  </div>
                </td>
  
  
                <!-- Participants -->
                <td>
                  <div class="participants-cell">
                    <strong>{{ trek.total_participants }}</strong>
                    <small>
                      {{ trek.registered_users }} registered users
                    </small>
                  </div>
                </td>
  
  
                <!-- Available Slots -->
                <td>
                  <div class="slots-cell">
                    <strong>
                      {{ trek.available_slots }} / {{ trek.total_slots }}
                    </strong>
  
                    <div class="slot-progress">
                      <div
                        class="slot-progress-fill"
                        :style="{
                          width: slotUsagePercent(trek) + '%'
                        }"
                      ></div>
                    </div>
  
                    <small>
                      {{ slotUsagePercent(trek) }}% occupied
                    </small>
                  </div>
                </td>
  
  
                <!-- Status -->
                <td>
                  <span
                    class="status-badge"
                    :class="statusClass(trek.status)"
                  >
                    {{ trek.status }}
                  </span>
                </td>
  
  
                <!-- Action -->
                <td>
                  <button
                    v-if="canManage(trek)"
                    type="button"
                    class="manage-button"
                    @click="openManageModal(trek)"
                  >
                    <i class="bi bi-pencil-square"></i>
                    Manage
                  </button>
  
                  <span
                    v-else
                    class="readonly-label"
                  >
                    <i class="bi bi-lock-fill"></i>
                    Read only
                  </span>
                </td>
  
              </tr>
  
            </tbody>
  
          </table>
  
        </div>
  
      </section>
  
  
      <!-- Manage Trek Modal -->
      <div
        v-if="selectedTrek"
        class="modal-overlay"
        @click.self="closeManageModal"
      >
  
        <section
          class="manage-modal"
          role="dialog"
          aria-modal="true"
          aria-labelledby="manage-modal-title"
        >
  
          <!-- Modal Header -->
          <header class="modal-header">
  
            <div>
              <p class="modal-eyebrow">TREK MANAGEMENT</p>
  
              <h2 id="manage-modal-title">
                {{ selectedTrek.name }}
              </h2>
  
              <p class="modal-subtitle">
                {{ selectedTrek.location }} · Trek #{{ selectedTrek.id }}
              </p>
            </div>
  
            <button
              type="button"
              class="modal-close"
              aria-label="Close modal"
              :disabled="saving"
              @click="closeManageModal"
            >
              <i class="bi bi-x-lg"></i>
            </button>
  
          </header>
  
  
          <!-- Modal Body -->
          <div class="modal-body">
  
            <div
              v-if="modalError"
              class="modal-error"
              role="alert"
            >
              <i class="bi bi-exclamation-circle"></i>
              {{ modalError }}
            </div>
  
  
            <!-- Current Trek Status -->
            <div class="current-status-box">
  
              <div>
                <span>Current Trek Status</span>
                <strong>{{ selectedTrek.status }}</strong>
              </div>
  
              <span
                class="status-badge"
                :class="statusClass(selectedTrek.status)"
              >
                {{ selectedTrek.status }}
              </span>
  
            </div>
  
  
            <!-- Slot Management -->
            <div class="form-section">
  
              <div class="form-section-heading">
                <h3>
                  <i class="bi bi-grid-3x3-gap-fill"></i>
                  Available Slots
                </h3>
  
                <span
                  v-if="!canEditSlots(selectedTrek)"
                  class="readonly-label"
                >
                  Locked
                </span>
              </div>
  
  
              <p class="field-description">
                Update the remaining slots available for registration.
              </p>
  
  
              <div class="slot-form-grid">
  
                <div class="form-group">
                  <label for="availableSlots">
                    Available Slots
                  </label>
  
                  <input
                    id="availableSlots"
                    v-model.number="form.available_slots"
                    type="number"
                    min="0"
                    :max="maximumAvailableSlots"
                    :disabled="!canEditSlots(selectedTrek) || saving"
                  />
                </div>
  
  
                <div class="form-group">
                  <label>Total Capacity</label>
  
                  <div class="readonly-input">
                    {{ selectedTrek.total_slots }}
                  </div>
                </div>
  
              </div>
  
  
              <div class="capacity-info">
  
                <div>
                  <span>Already booked participants</span>
                  <strong>{{ selectedTrek.total_participants }}</strong>
                </div>
  
                <div>
                  <span>Maximum remaining slots</span>
                  <strong>{{ maximumAvailableSlots }}</strong>
                </div>
  
              </div>
  
  
              <div class="capacity-warning">
                <i class="bi bi-info-circle"></i>
  
                Available slots + already booked participants
                must not exceed the total trek capacity.
              </div>
  
            </div>
  
  
            <!-- Status Management -->
            <div class="form-section">
  
              <div class="form-section-heading">
                <h3>
                  <i class="bi bi-arrow-left-right"></i>
                  Trek Status
                </h3>
              </div>
  
              <p class="field-description">
                Update the trek's current operational status.
              </p>
  
  
              <div class="form-group">
  
                <label for="trekStatus">
                  Select Status
                </label>
  
                <select
                  id="trekStatus"
                  v-model="form.status"
                  :disabled="saving"
                >
  
                  <option
                    v-for="status in availableStatusOptions(selectedTrek)"
                    :key="status"
                    :value="status"
                  >
                    {{ status }}
                  </option>
  
                </select>
  
              </div>
  
  
              <!-- Lifecycle Guidance -->
              <div class="lifecycle-note">
  
                <div
                  v-if="['OPEN', 'CLOSED'].includes(selectedTrek.status)"
                >
                  <i class="bi bi-info-circle"></i>
  
                  You can open or close registrations, or mark this trek
                  as started when the trekking activity begins.
                </div>
  
                <div v-else-if="selectedTrek.status === 'STARTED'">
                  <i class="bi bi-info-circle"></i>
  
                  This trek has started. You can now mark it as completed.
                  Available slot changes are disabled.
                </div>
  
                <div v-else>
                  <i class="bi bi-check-circle"></i>
  
                  This trek is completed. No further modifications are allowed.
                </div>
  
              </div>
  
            </div>
  
          </div>
  
  
          <!-- Modal Footer -->
          <footer class="modal-footer">
  
            <button
              type="button"
              class="cancel-button"
              :disabled="saving"
              @click="closeManageModal"
            >
              Cancel
            </button>
  
  
            <button
              v-if="selectedTrek.status !== 'COMPLETED'"
              type="button"
              class="save-button"
              :disabled="saving || !isFormValid"
              @click="saveChanges"
            >
              <i class="bi bi-check2-circle"></i>
  
              {{ saving ? 'Saving...' : 'Save Changes' }}
            </button>
  
          </footer>
  
        </section>
  
      </div>
  
    </div>
  </template>
  
  
  <script setup>
  import { ref, computed, onMounted } from 'vue'
  import api from '@/services/api'
  
  
  // ---------------------------------------------------
  // PAGE STATES
  // ---------------------------------------------------
  
  const loading = ref(true)
  const saving = ref(false)
  
  const error = ref('')
  const success = ref('')
  const modalError = ref('')
  
  
  // ---------------------------------------------------
  // TREK DATA
  // ---------------------------------------------------
  
  const treks = ref([])
  
  
  // ---------------------------------------------------
  // SEARCH AND FILTERS
  // ---------------------------------------------------
  
  const searchInput = ref('')
  const statusFilter = ref('')
  
  
  // ---------------------------------------------------
  // SELECTED TREK
  // ---------------------------------------------------
  
  const selectedTrek = ref(null)
  
  
  // ---------------------------------------------------
  // FORM DATA
  // ---------------------------------------------------
  
  const form = ref({
    available_slots: 0,
    status: ''
  })
  
  
  // ---------------------------------------------------
  // SUMMARY
  // ---------------------------------------------------
  
  const summary = computed(() => {
  
    return {
      total: treks.value.length,
  
      open: treks.value.filter(
        trek => String(trek.status).toUpperCase() === 'OPEN'
      ).length,
  
      started: treks.value.filter(
        trek => String(trek.status).toUpperCase() === 'STARTED'
      ).length,
  
      completed: treks.value.filter(
        trek => String(trek.status).toUpperCase() === 'COMPLETED'
      ).length
    }
  
  })
  
  
  // ---------------------------------------------------
  // FILTERED TREKS
  // ---------------------------------------------------
  
  const filteredTreks = computed(() => {
  
    const search = searchInput.value.toLowerCase().trim()
  
    return treks.value.filter(trek => {
  
      const matchesSearch =
        !search ||
        String(trek.name || '').toLowerCase().includes(search) ||
        String(trek.location || '').toLowerCase().includes(search) ||
        String(trek.id).includes(search)
  
      const matchesStatus =
        !statusFilter.value ||
        String(trek.status).toUpperCase() === statusFilter.value
  
      return matchesSearch && matchesStatus
  
    })
  
  })
  
  
  // ---------------------------------------------------
  // SLOT VALIDATION
  // ---------------------------------------------------
  
  const maximumAvailableSlots = computed(() => {
  
    if (!selectedTrek.value) return 0
  
    const totalSlots = Number(
      selectedTrek.value.total_slots || 0
    )
  
    const bookedParticipants = Number(
      selectedTrek.value.total_participants || 0
    )
  
    return Math.max(
      totalSlots - bookedParticipants,
      0
    )
  
  })
  
  
  const isFormValid = computed(() => {
  
    if (!selectedTrek.value) return false
  
    const currentStatus = selectedTrek.value.status
  
    const requestedStatus = form.value.status
  
    if (
      !availableStatusOptions(selectedTrek.value).includes(requestedStatus)
    ) {
      return false
    }
  
    // Slot validation is required only while the trek
    // is OPEN or CLOSED.
    if (canEditSlots(selectedTrek.value)) {
  
      const slots = Number(form.value.available_slots)
  
      if (
        !Number.isInteger(slots) ||
        slots < 0 ||
        slots > maximumAvailableSlots.value
      ) {
        return false
      }
  
    }
  
    return requestedStatus !== '' &&
      (
        requestedStatus !== currentStatus ||
        (
          canEditSlots(selectedTrek.value) &&
          Number(form.value.available_slots) !==
            Number(selectedTrek.value.available_slots)
        )
      )
  
  })
  
  
  // ---------------------------------------------------
  // LOAD ASSIGNED TREKS
  // ---------------------------------------------------
  
  async function loadTreks() {
  
    loading.value = true
    error.value = ''
  
    try {
  
      // Reuse the existing working Staff Dashboard API.
      // It already returns only treks assigned to this staff account.
  
      const response = await api.get('/staff/dashboard')
  
      if (!Array.isArray(response.data.treks)) {
        throw new Error('Invalid assigned trek response.')
      }
  
      treks.value = response.data.treks.map(trek => ({
        ...trek,
        status: String(trek.status || '').toUpperCase(),
        available_slots: Number(trek.available_slots || 0),
        total_slots: Number(trek.total_slots || 0),
        registered_users: Number(trek.registered_users || 0),
        total_participants: Number(trek.total_participants || 0)
      }))
  
    } catch (err) {
  
      console.error('Error loading assigned treks:', err)
  
      error.value =
        err.response?.data?.message ||
        err.message ||
        'Could not load assigned treks. Please try again.'
  
    } finally {
  
      loading.value = false
  
    }
  
  }
  
  
  // ---------------------------------------------------
  // OPEN MANAGE MODAL
  // ---------------------------------------------------
  
  function openManageModal(trek) {
  
    if (!canManage(trek)) return
  
    selectedTrek.value = trek
  
    form.value = {
      available_slots: Number(trek.available_slots),
      status: trek.status
    }
  
    modalError.value = ''
  
  }
  
  
  // ---------------------------------------------------
  // CLOSE MODAL
  // ---------------------------------------------------
  
  function closeManageModal() {
  
    if (saving.value) return
  
    selectedTrek.value = null
    modalError.value = ''
  
  }
  
  
  // ---------------------------------------------------
  // CHECK IF TREK CAN BE MANAGED
  // ---------------------------------------------------
  
  function canManage(trek) {
  
    if (!trek) return false
  
    return [
      'OPEN',
      'CLOSED',
      'STARTED'
    ].includes(String(trek.status).toUpperCase())
  
  }
  
  
  // ---------------------------------------------------
  // CHECK IF SLOTS CAN BE EDITED
  // ---------------------------------------------------
  
  function canEditSlots(trek) {
  
    if (!trek) return false
  
    return [
      'OPEN',
      'CLOSED'
    ].includes(String(trek.status).toUpperCase())
  
  }
  
  
  // ---------------------------------------------------
  // AVAILABLE STATUS OPTIONS
  // ---------------------------------------------------
  
  function availableStatusOptions(trek) {
  
    if (!trek) return []
  
    const status = String(trek.status).toUpperCase()
  
    if (status === 'OPEN' || status === 'CLOSED') {
      return ['OPEN', 'CLOSED', 'STARTED']
    }
  
    if (status === 'STARTED') {
      return ['STARTED', 'COMPLETED']
    }
  
    if (status === 'COMPLETED') {
      return ['COMPLETED']
    }
  
    return [status]
  
  }
  
  
  // ---------------------------------------------------
  // SAVE TREK CHANGES
  // ---------------------------------------------------
  
  async function saveChanges() {
  
    if (!selectedTrek.value || !isFormValid.value) return
  
    saving.value = true
    modalError.value = ''
    error.value = ''
    success.value = ''
  
    const trek = selectedTrek.value
  
    const payload = {
      status: form.value.status
    }
  
    // Slots can only be modified before a trek starts.
    if (canEditSlots(trek)) {
      payload.available_slots = Number(form.value.available_slots)
    }
  
    try {
  
      const response = await api.put(
        `/staff/treks/${trek.id}/manage`,
        payload
      )
  
      const updatedTrek = {
        ...trek,
        ...response.data.trek,
        status: String(response.data.trek.status).toUpperCase()
      }
  
      // Update the displayed trek without waiting
      // for another full dashboard request.
      treks.value = treks.value.map(item =>
        item.id === updatedTrek.id
          ? updatedTrek
          : item
      )
  
      success.value =
        response.data.message ||
        'Trek updated successfully.'
  
      selectedTrek.value = null
  
    } catch (err) {
  
      console.error('Error updating trek:', err)
  
      modalError.value =
        err.response?.data?.message ||
        'Could not update trek. Please try again.'
  
    } finally {
  
      saving.value = false
  
    }
  
  }
  
  
  // ---------------------------------------------------
  // CLEAR FILTERS
  // ---------------------------------------------------
  
  function clearFilters() {
  
    searchInput.value = ''
    statusFilter.value = ''
  
  }
  
  
  // ---------------------------------------------------
  // FORMAT DATE
  // ---------------------------------------------------
  
  function formatDate(value) {
  
    if (!value) return '—'
  
    const parts = String(value).slice(0, 10).split('-')
  
    if (parts.length !== 3) return value
  
    const [year, month, day] = parts
  
    return `${day} ${new Date(
      Number(year),
      Number(month) - 1,
      Number(day)
    ).toLocaleString('en-IN', {
      month: 'short'
    })} ${year}`
  
  }
  
  
  // ---------------------------------------------------
  // STATUS CLASS
  // ---------------------------------------------------
  
  function statusClass(value) {
  
    return String(value || 'unknown')
      .toLowerCase()
      .replaceAll(' ', '-')
  
  }
  
  
  // ---------------------------------------------------
  // SLOT USAGE
  // ---------------------------------------------------
  
  function slotUsagePercent(trek) {
  
    const total = Number(trek.total_slots || 0)
    const available = Number(trek.available_slots || 0)
  
    if (total <= 0) return 0
  
    const occupied = Math.max(total - available, 0)
  
    return Math.min(
      Math.round((occupied / total) * 100),
      100
    )
  
  }
  
  
  // ---------------------------------------------------
  // INITIAL LOAD
  // ---------------------------------------------------
  
  onMounted(() => {
    loadTreks()
  })
  </script>
  
  
  <style scoped>
  .manage-treks-page {
    min-height: 100%;
    padding: 32px;
    background: #f8fafc;
  }
  
  
  /* Page Header */
  .page-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 18px;
    margin-bottom: 27px;
  }
  
  .eyebrow {
    margin: 0 0 8px;
    color: #16a34a;
    font-size: 11px;
    font-weight: 750;
    letter-spacing: 1.4px;
  }
  
  .page-header h1 {
    margin: 0;
    color: #111827;
    font-size: 29px;
    font-weight: 750;
  }
  
  .subtitle {
    margin: 8px 0 0;
    color: #6b7280;
    font-size: 13px;
  }
  
  
  /* Refresh Button */
  .refresh-button {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 8px;
    padding: 10px 15px;
    border: 1px solid #d1d5db;
    border-radius: 9px;
    background: #fff;
    color: #374151;
    font-size: 13px;
    font-weight: 650;
    cursor: pointer;
  }
  
  .refresh-button:hover:not(:disabled) {
    border-color: #22c55e;
    background: #f0fdf4;
    color: #15803d;
  }
  
  
  /* Messages */
  .success-message,
  .error-message {
    display: flex;
    align-items: center;
    gap: 10px;
    margin-bottom: 20px;
    padding: 13px 16px;
    border-radius: 9px;
    font-size: 13px;
  }
  
  .success-message {
    border: 1px solid #bbf7d0;
    background: #f0fdf4;
    color: #15803d;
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
    border: none;
    background: transparent;
    color: #991b1b;
    font-weight: 700;
    cursor: pointer;
  }
  
  
  /* Statistics */
  .stats-grid {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 17px;
    margin-bottom: 28px;
  }
  
  .stat-card {
    display: flex;
    align-items: center;
    gap: 14px;
    min-width: 0;
    padding: 20px;
    border: 1px solid #e5e7eb;
    border-radius: 13px;
    background: #fff;
    box-shadow: 0 5px 18px rgba(15, 23, 42, 0.04);
  }
  
  .stat-icon {
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
    width: 45px;
    height: 45px;
    border-radius: 11px;
    font-size: 19px;
  }
  
  .total-icon {
    background: #eff6ff;
    color: #2563eb;
  }
  
  .open-icon {
    background: #dcfce7;
    color: #15803d;
  }
  
  .started-icon {
    background: #dbeafe;
    color: #1d4ed8;
  }
  
  .completed-icon {
    background: #f3e8ff;
    color: #9333ea;
  }
  
  .stat-card h2 {
    margin: 0;
    color: #111827;
    font-size: 25px;
    font-weight: 750;
  }
  
  .stat-card p {
    margin: 5px 0 0;
    color: #6b7280;
    font-size: 12px;
  }
  
  
  /* List Card */
  .list-card {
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
    gap: 14px;
    margin-bottom: 21px;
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
    font-size: 12px;
  }
  
  .count-badge {
    padding: 7px 11px;
    border-radius: 20px;
    background: #f0fdf4;
    color: #15803d;
    font-size: 11px;
    font-weight: 750;
  }
  
  
  /* Search and Filters */
  .filter-bar {
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    gap: 11px;
    margin-bottom: 21px;
  }
  
  .search-box {
    display: flex;
    align-items: center;
    flex: 1;
    min-width: 230px;
    gap: 10px;
    padding: 0 13px;
    border: 1px solid #d1d5db;
    border-radius: 9px;
    background: #fff;
    color: #9ca3af;
  }
  
  .search-box:focus-within {
    border-color: #22c55e;
    box-shadow: 0 0 0 3px rgba(34, 197, 94, 0.1);
  }
  
  .search-box input {
    width: 100%;
    min-height: 43px;
    border: none;
    outline: none;
    background: transparent;
    color: #111827;
    font: inherit;
    font-size: 13px;
  }
  
  .status-filter {
    min-height: 45px;
    padding: 9px 12px;
    border: 1px solid #d1d5db;
    border-radius: 9px;
    background: #fff;
    color: #374151;
    font: inherit;
    font-size: 12px;
  }
  
  .clear-button {
    padding: 10px 13px;
    border: 1px solid #d1d5db;
    border-radius: 8px;
    background: #fff;
    color: #4b5563;
    font-size: 12px;
    cursor: pointer;
  }
  
  .clear-button:hover {
    background: #f3f4f6;
  }
  
  
  /* Table */
  .table-wrapper {
    width: 100%;
    overflow-x: auto;
  }
  
  .treks-table {
    width: 100%;
    min-width: 950px;
    border-collapse: collapse;
    text-align: left;
  }
  
  .treks-table thead {
    background: #f9fafb;
  }
  
  .treks-table th {
    padding: 14px 12px;
    border-bottom: 1px solid #e5e7eb;
    color: #6b7280;
    font-size: 10px;
    font-weight: 750;
    letter-spacing: 0.5px;
    text-transform: uppercase;
    white-space: nowrap;
  }
  
  .treks-table td {
    padding: 15px 12px;
    border-bottom: 1px solid #f1f5f9;
    color: #374151;
    font-size: 12px;
    vertical-align: middle;
  }
  
  .treks-table tbody tr:hover {
    background: #fafafa;
  }
  
  
  /* Table Cell Details */
  .trek-name-cell strong {
    display: block;
    color: #111827;
    font-size: 13px;
    font-weight: 700;
  }
  
  .trek-name-cell small {
    display: block;
    margin-top: 5px;
    color: #9ca3af;
    font-size: 10px;
  }
  
  .location-text {
    display: flex;
    align-items: center;
    gap: 5px;
    white-space: nowrap;
  }
  
  .location-text i {
    color: #16a34a;
  }
  
  .difficulty-text {
    display: block;
    margin-top: 5px;
    color: #9ca3af;
    font-size: 10px;
  }
  
  .date-cell span,
  .date-cell small {
    display: block;
    white-space: nowrap;
  }
  
  .date-cell small {
    margin-top: 5px;
    color: #9ca3af;
    font-size: 10px;
  }
  
  .participants-cell strong {
    display: block;
    color: #111827;
    font-size: 15px;
  }
  
  .participants-cell small {
    display: block;
    margin-top: 4px;
    color: #9ca3af;
    font-size: 10px;
  }
  
  
  /* Slot Progress */
  .slots-cell {
    min-width: 125px;
  }
  
  .slots-cell strong {
    color: #111827;
    font-size: 12px;
  }
  
  .slot-progress {
    width: 100%;
    height: 6px;
    margin-top: 8px;
    overflow: hidden;
    border-radius: 8px;
    background: #e5e7eb;
  }
  
  .slot-progress-fill {
    height: 100%;
    border-radius: 8px;
    background: #22c55e;
  }
  
  .slots-cell small {
    display: block;
    margin-top: 5px;
    color: #9ca3af;
    font-size: 10px;
  }
  
  
  /* Status Badges */
  .status-badge {
    display: inline-flex;
    align-items: center;
    padding: 6px 9px;
    border-radius: 20px;
    font-size: 10px;
    font-weight: 750;
    white-space: nowrap;
  }
  
  .status-badge.open {
    background: #dcfce7;
    color: #15803d;
  }
  
  .status-badge.closed {
    background: #fee2e2;
    color: #b91c1c;
  }
  
  .status-badge.started {
    background: #dbeafe;
    color: #1d4ed8;
  }
  
  .status-badge.completed {
    background: #f3e8ff;
    color: #7e22ce;
  }
  
  
  /* Manage Button */
  .manage-button {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 6px;
    padding: 8px 10px;
    border: 1px solid #bbf7d0;
    border-radius: 7px;
    background: #f0fdf4;
    color: #15803d;
    font-size: 11px;
    font-weight: 650;
    cursor: pointer;
    white-space: nowrap;
  }
  
  .manage-button:hover {
    border-color: #22c55e;
    background: #dcfce7;
  }
  
  .readonly-label {
    display: inline-flex;
    align-items: center;
    gap: 5px;
    color: #9ca3af;
    font-size: 10px;
  }
  
  
  /* Loading and Empty States */
  .empty-state {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    min-height: 220px;
    padding: 25px;
    color: #9ca3af;
    text-align: center;
  }
  
  .empty-state > i {
    margin-bottom: 12px;
    font-size: 32px;
  }
  
  .empty-state h3 {
    margin: 0;
    color: #374151;
    font-size: 16px;
  }
  
  .empty-state p {
    margin: 7px 0 0;
    font-size: 12px;
  }
  
  .loading-icon {
    animation: spin 1s linear infinite;
  }
  
  @keyframes spin {
    to {
      transform: rotate(360deg);
    }
  }
  
  
  /* Modal */
  .modal-overlay {
    position: fixed;
    inset: 0;
    z-index: 1000;
    display: flex;
    align-items: center;
    justify-content: center;
    overflow-y: auto;
    padding: 22px;
    background: rgba(15, 23, 42, 0.55);
  }
  
  .manage-modal {
    width: 100%;
    max-width: 620px;
    max-height: 92vh;
    overflow-y: auto;
    border-radius: 15px;
    background: #fff;
    box-shadow: 0 20px 60px rgba(0, 0, 0, 0.2);
  }
  
  .modal-header {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    gap: 15px;
    padding: 23px 25px;
    border-bottom: 1px solid #e5e7eb;
  }
  
  .modal-eyebrow {
    margin: 0 0 6px;
    color: #16a34a;
    font-size: 10px;
    font-weight: 750;
    letter-spacing: 1px;
  }
  
  .modal-header h2 {
    margin: 0;
    color: #111827;
    font-size: 20px;
    font-weight: 750;
  }
  
  .modal-subtitle {
    margin: 7px 0 0;
    color: #6b7280;
    font-size: 12px;
  }
  
  .modal-close {
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
    width: 34px;
    height: 34px;
    border: none;
    border-radius: 8px;
    background: #f3f4f6;
    color: #6b7280;
    cursor: pointer;
  }
  
  .modal-close:hover:not(:disabled) {
    background: #e5e7eb;
    color: #111827;
  }
  
  .modal-body {
    padding: 22px 25px;
  }
  
  
  /* Modal Errors */
  .modal-error {
    display: flex;
    align-items: flex-start;
    gap: 9px;
    margin-bottom: 17px;
    padding: 12px;
    border: 1px solid #fecaca;
    border-radius: 8px;
    background: #fef2f2;
    color: #b91c1c;
    font-size: 12px;
    line-height: 1.5;
  }
  
  
  /* Current Status */
  .current-status-box {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 12px;
    margin-bottom: 22px;
    padding: 14px;
    border: 1px solid #e5e7eb;
    border-radius: 9px;
    background: #fafafa;
  }
  
  .current-status-box div {
    display: flex;
    flex-direction: column;
    gap: 5px;
  }
  
  .current-status-box div span {
    color: #9ca3af;
    font-size: 11px;
  }
  
  .current-status-box div strong {
    color: #111827;
    font-size: 14px;
  }
  
  
  /* Form Sections */
  .form-section {
    margin-bottom: 24px;
  }
  
  .form-section:last-child {
    margin-bottom: 0;
  }
  
  .form-section-heading {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 12px;
    margin-bottom: 7px;
  }
  
  .form-section-heading h3 {
    display: flex;
    align-items: center;
    gap: 9px;
    margin: 0;
    color: #111827;
    font-size: 14px;
    font-weight: 750;
  }
  
  .form-section-heading h3 i {
    color: #16a34a;
  }
  
  .field-description {
    margin: 0 0 15px;
    color: #6b7280;
    font-size: 11px;
    line-height: 1.5;
  }
  
  .slot-form-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 13px;
  }
  
  .form-group {
    display: flex;
    flex-direction: column;
    gap: 7px;
    min-width: 0;
  }
  
  .form-group label {
    color: #374151;
    font-size: 12px;
    font-weight: 650;
  }
  
  .form-group input,
  .form-group select,
  .readonly-input {
    width: 100%;
    min-height: 43px;
    padding: 10px 12px;
    border: 1px solid #d1d5db;
    border-radius: 8px;
    background: #fff;
    color: #111827;
    font: inherit;
    font-size: 13px;
    outline: none;
  }
  
  .form-group input:focus:not(:disabled),
  .form-group select:focus:not(:disabled) {
    border-color: #22c55e;
    box-shadow: 0 0 0 3px rgba(34, 197, 94, 0.1);
  }
  
  .form-group input:disabled,
  .form-group select:disabled {
    background: #f3f4f6;
    color: #9ca3af;
    cursor: not-allowed;
  }
  
  .readonly-input {
    display: flex;
    align-items: center;
    background: #f3f4f6;
    color: #6b7280;
  }
  
  
  /* Capacity Information */
  .capacity-info {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 11px;
    margin-top: 14px;
  }
  
  .capacity-info > div {
    display: flex;
    flex-direction: column;
    gap: 5px;
    padding: 12px;
    border: 1px solid #e5e7eb;
    border-radius: 8px;
    background: #fafafa;
  }
  
  .capacity-info span {
    color: #9ca3af;
    font-size: 10px;
  }
  
  .capacity-info strong {
    color: #111827;
    font-size: 15px;
  }
  
  .capacity-warning {
    display: flex;
    align-items: flex-start;
    gap: 8px;
    margin-top: 12px;
    padding: 11px;
    border: 1px solid #dbeafe;
    border-radius: 8px;
    background: #eff6ff;
    color: #1e40af;
    font-size: 11px;
    line-height: 1.5;
  }
  
  .capacity-warning i {
    flex-shrink: 0;
    margin-top: 1px;
  }
  
  
  /* Lifecycle Note */
  .lifecycle-note {
    margin-top: 13px;
    padding: 12px;
    border-radius: 8px;
    background: #f0fdf4;
    color: #166534;
    font-size: 11px;
    line-height: 1.6;
  }
  
  .lifecycle-note > div {
    display: flex;
    align-items: flex-start;
    gap: 8px;
  }
  
  .lifecycle-note i {
    flex-shrink: 0;
    margin-top: 2px;
  }
  
  
  /* Modal Footer */
  .modal-footer {
    display: flex;
    justify-content: flex-end;
    gap: 10px;
    padding: 16px 25px;
    border-top: 1px solid #e5e7eb;
  }
  
  .cancel-button,
  .save-button {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 8px;
    min-height: 40px;
    padding: 9px 15px;
    border-radius: 8px;
    font: inherit;
    font-size: 12px;
    font-weight: 650;
    cursor: pointer;
    transition: 0.2s ease;
  }
  
  .cancel-button {
    border: 1px solid #d1d5db;
    background: #fff;
    color: #374151;
  }
  
  .cancel-button:hover:not(:disabled) {
    background: #f3f4f6;
  }
  
  .save-button {
    border: 1px solid #22c55e;
    background: #22c55e;
    color: #fff;
  }
  
  .save-button:hover:not(:disabled) {
    border-color: #16a34a;
    background: #16a34a;
  }
  
  
  /* Responsive */
  @media (max-width: 1050px) {
    .stats-grid {
      grid-template-columns: repeat(2, minmax(0, 1fr));
    }
  }
  
  @media (max-width: 650px) {
    .manage-treks-page {
      padding: 18px;
    }
  
    .page-header h1 {
      font-size: 24px;
    }
  
    .stats-grid {
      grid-template-columns: 1fr;
      gap: 12px;
    }
  
    .list-card {
      padding: 17px;
    }
  
    .filter-bar {
      align-items: stretch;
    }
  
    .search-box {
      flex-basis: 100%;
    }
  
    .status-filter,
    .clear-button {
      flex: 1;
    }
  
    .modal-overlay {
      align-items: flex-start;
      padding: 12px;
    }
  
    .manage-modal {
      max-height: 96vh;
    }
  
    .modal-header,
    .modal-body {
      padding: 18px;
    }
  
    .modal-footer {
      padding: 14px 18px;
    }
  
    .slot-form-grid,
    .capacity-info {
      grid-template-columns: 1fr;
    }
  }
  </style>