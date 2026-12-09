<template>
    <div class="users-page">
      <header class="page-header">
        <div>
          <p class="eyebrow">USER MANAGEMENT</p>
          <h1>Manage Users</h1>
          <p class="subtitle">
            View registered trekkers and manage their account status.
          </p>
        </div>
  
        <button
          type="button"
          class="primary-button"
          :disabled="loading"
          @click="loadUsers"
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
  
        <button type="button" @click="loadUsers">
          Retry
        </button>
      </div>
  
      <!-- User Statistics -->
      <section class="stats-grid">
  
        <div class="stat-card">
          <div class="stat-icon total-icon">
            <i class="bi bi-people"></i>
          </div>
  
          <div>
            <p>Total Users</p>
            <h2>{{ summary.total_users }}</h2>
          </div>
        </div>
  
        <div class="stat-card">
          <div class="stat-icon active-icon">
            <i class="bi bi-person-check"></i>
          </div>
  
          <div>
            <p>Active Users</p>
            <h2>{{ summary.active_users }}</h2>
          </div>
        </div>
  
        <div class="stat-card">
          <div class="stat-icon inactive-icon">
            <i class="bi bi-person-x"></i>
          </div>
  
          <div>
            <p>Deactivated Users</p>
            <h2>{{ summary.inactive_users }}</h2>
          </div>
        </div>
  
        <div class="stat-card">
          <div class="stat-icon bookings-icon">
            <i class="bi bi-ticket-perforated"></i>
          </div>
  
          <div>
            <p>Total Bookings</p>
            <h2>{{ summary.total_bookings }}</h2>
          </div>
        </div>
  
      </section>
  
      <!-- User List -->
      <section class="list-card">
  
        <div class="section-header">
          <div>
            <h2>Registered Users</h2>
            <p>
              All trekker accounts registered in TrekMate.
            </p>
          </div>
  
          <span class="count-badge">
            {{ loading ? 'Loading...' : `${pagination.total} users` }}
          </span>
        </div>
  
        <!-- Search and Filters -->
        <div class="filter-bar">
  
          <div class="search-box">
            <i class="bi bi-search"></i>
  
            <input
              v-model.trim="searchInput"
              type="text"
              placeholder="Search by ID, username, email or phone..."
              @keyup.enter="applyFilters"
            />
          </div>
  
          <select
            v-model="statusFilter"
            class="status-filter"
            @change="applyFilters"
          >
            <option value="">All Users</option>
            <option value="ACTIVE">Active</option>
            <option value="INACTIVE">Deactivated</option>
          </select>
  
          <button
            type="button"
            class="primary-button search-button"
            @click="applyFilters"
          >
            Search
          </button>
  
          <button
            v-if="searchInput || statusFilter"
            type="button"
            class="secondary-button"
            @click="clearFilters"
          >
            Clear
          </button>
  
        </div>
  
        <!-- Loading State -->
        <div v-if="loading" class="empty-state">
          <i class="bi bi-arrow-repeat loading-icon"></i>
          <p>Loading users...</p>
        </div>
  
        <!-- Empty State -->
        <div
          v-else-if="!users.length && !error"
          class="empty-state"
        >
          <i class="bi bi-people"></i>
          <h3>No users found</h3>
          <p>
            No registered users match your search.
          </p>
        </div>
  
        <!-- Users Table -->
        <div v-else-if="users.length" class="table-wrapper">
  
          <table class="users-table">
            <thead>
              <tr>
                <th>User</th>
                <th>Contact Details</th>
                <th>Registered On</th>
                <th>Bookings</th>
                <th>Account Status</th>
                <th>Actions</th>
              </tr>
            </thead>
  
            <tbody>
              <tr
                v-for="user in users"
                :key="user.id"
              >
  
                <!-- User Information -->
                <td>
                  <div class="user-cell">
                    <div class="user-avatar">
                      {{ user.username?.charAt(0)?.toUpperCase() || 'U' }}
                    </div>
  
                    <div>
                      <span class="user-name">
                        {{ user.username }}
                      </span>
  
                      <small class="user-id">
                        ID: {{ user.id }}
                      </small>
                    </div>
                  </div>
                </td>
  
                <!-- Contact -->
                <td>
                  <span class="contact-email">
                    {{ user.email }}
                  </span>
  
                  <small class="contact-phone">
                    {{ user.phone || 'Phone not provided' }}
                  </small>
                </td>
  
                <!-- Registration Date -->
                <td>
                  {{ formatDate(user.created_at) }}
                </td>
  
                <!-- Booking Count -->
                <td>
                  <span class="booking-count">
                    <i class="bi bi-ticket-perforated"></i>
                    {{ user.booking_count }}
                  </span>
                </td>
  
                <!-- Account Status -->
                <td>
                  <span
                    class="status-badge"
                    :class="user.is_active ? 'active' : 'inactive'"
                  >
                    <i
                      :class="user.is_active
                        ? 'bi bi-check-circle-fill'
                        : 'bi bi-x-circle-fill'"
                    ></i>
  
                    {{ user.is_active ? 'ACTIVE' : 'DEACTIVATED' }}
                  </span>
                </td>
  
                <!-- Actions -->
                <td>
                  <div class="action-buttons">
  
                    <button
                      type="button"
                      class="view-button"
                      @click="viewUser(user)"
                    >
                      <i class="bi bi-eye"></i>
                      View
                    </button>
  
                    <button
                      type="button"
                      class="status-button"
                      :class="user.is_active ? 'deactivate-button' : 'activate-button'"
                      :disabled="changingUserId === user.id"
                      @click="changeUserStatus(user)"
                    >
                      <i
                        :class="user.is_active
                          ? 'bi bi-person-x'
                          : 'bi bi-person-check'"
                      ></i>
  
                      {{
                        changingUserId === user.id
                          ? 'Updating...'
                          : (user.is_active ? 'Deactivate' : 'Activate')
                      }}
                    </button>
  
                  </div>
                </td>
  
              </tr>
            </tbody>
          </table>
  
        </div>
  
        <!-- Pagination -->
        <div
          v-if="!loading && pagination.total > 0"
          class="pagination-section"
        >
          <p>
            Showing
            {{ (pagination.page - 1) * pagination.per_page + 1 }}
            to
            {{ Math.min(pagination.page * pagination.per_page, pagination.total) }}
            of {{ pagination.total }} users
          </p>
  
          <div class="pagination-controls">
  
            <button
              type="button"
              class="page-button"
              :disabled="pagination.page <= 1"
              @click="changePage(pagination.page - 1)"
            >
              <i class="bi bi-chevron-left"></i>
              Previous
            </button>
  
            <span class="page-number">
              Page {{ pagination.page }} of {{ pagination.pages }}
            </span>
  
            <button
              type="button"
              class="page-button"
              :disabled="pagination.page >= pagination.pages"
              @click="changePage(pagination.page + 1)"
            >
              Next
              <i class="bi bi-chevron-right"></i>
            </button>
  
          </div>
        </div>
  
      </section>
  
      <!-- User Details Modal -->
      <div
        v-if="selectedUser"
        class="modal-overlay"
        @click.self="selectedUser = null"
      >
        <section
          class="details-modal"
          role="dialog"
          aria-modal="true"
          aria-labelledby="user-modal-title"
        >
  
          <header class="modal-header">
            <div>
              <p class="modal-eyebrow">USER INFORMATION</p>
              <h2 id="user-modal-title">
                {{ selectedUser.username }}
              </h2>
            </div>
  
            <button
              type="button"
              class="modal-close"
              aria-label="Close user details"
              @click="selectedUser = null"
            >
              <i class="bi bi-x-lg"></i>
            </button>
          </header>
  
          <div class="modal-body">
  
            <div class="profile-summary">
              <div class="large-avatar">
                {{ selectedUser.username?.charAt(0)?.toUpperCase() || 'U' }}
              </div>
  
              <div>
                <h3>{{ selectedUser.username }}</h3>
                <p>User ID: #{{ selectedUser.id }}</p>
  
                <span
                  class="status-badge"
                  :class="selectedUser.is_active ? 'active' : 'inactive'"
                >
                  {{ selectedUser.is_active ? 'ACTIVE' : 'DEACTIVATED' }}
                </span>
              </div>
            </div>
  
            <div class="detail-section">
              <h3>
                <i class="bi bi-person-lines-fill"></i>
                Profile Details
              </h3>
  
              <div class="detail-grid">
  
                <div class="detail-item">
                  <span>Username</span>
                  <strong>{{ selectedUser.username }}</strong>
                </div>
  
                <div class="detail-item">
                  <span>Email</span>
                  <strong>{{ selectedUser.email }}</strong>
                </div>
  
                <div class="detail-item">
                  <span>Phone</span>
                  <strong>{{ selectedUser.phone || 'Not provided' }}</strong>
                </div>
  
                <div class="detail-item">
                  <span>Registered On</span>
                  <strong>{{ formatDateTime(selectedUser.created_at) }}</strong>
                </div>
  
                <div class="detail-item">
                  <span>Total Bookings</span>
                  <strong>{{ selectedUser.booking_count }}</strong>
                </div>
  
                <div class="detail-item">
                  <span>Total Participants</span>
                  <strong>{{ selectedUser.participant_count }}</strong>
                </div>
  
                <div class="detail-item">
                  <span>Last Booking</span>
                  <strong>{{ formatDateTime(selectedUser.last_booking_date) }}</strong>
                </div>
  
              </div>
            </div>
  
            <div class="history-note">
              <i class="bi bi-shield-check"></i>
              <span>
                Deactivating this account does not delete the user's
                booking records or trekking history.
              </span>
            </div>
  
          </div>
  
          <footer class="modal-footer">
  
            <button
              type="button"
              class="secondary-button"
              @click="selectedUser = null"
            >
              Close
            </button>
  
            <button
              type="button"
              class="status-button"
              :class="selectedUser.is_active ? 'deactivate-button' : 'activate-button'"
              :disabled="changingUserId === selectedUser.id"
              @click="changeUserStatus(selectedUser)"
            >
              {{
                changingUserId === selectedUser.id
                  ? 'Updating...'
                  : (selectedUser.is_active ? 'Deactivate User' : 'Activate User')
              }}
            </button>
  
          </footer>
  
        </section>
      </div>
  
    </div>
  </template>
  
  
  <script setup>
  import { ref, onMounted } from 'vue'
  import api from '@/services/api'
  
  
  // User data
  const users = ref([])
  
  
  // Page states
  const loading = ref(true)
  const error = ref('')
  const success = ref('')
  
  
  // Search and filters
  const searchInput = ref('')
  const appliedSearch = ref('')
  const statusFilter = ref('')
  
  
  // Pagination
  const pagination = ref({
    page: 1,
    per_page: 10,
    total: 0,
    pages: 1
  })
  
  
  // User statistics
  const summary = ref({
    total_users: 0,
    active_users: 0,
    inactive_users: 0,
    total_bookings: 0
  })
  
  
  // Selected user for details
  const selectedUser = ref(null)
  
  
  // Loading state for individual user action
  const changingUserId = ref(null)
  
  
  // Load registered users
  async function loadUsers() {
    loading.value = true
    error.value = ''
  
    try {
      const response = await api.get('/admin/users', {
        params: {
          page: pagination.value.page,
          per_page: pagination.value.per_page,
          search: appliedSearch.value || undefined,
          status: statusFilter.value || undefined
        }
      })
  
      const data = response.data
  
      if (!Array.isArray(data.users)) {
        throw new Error('The server returned an invalid user list.')
      }
  
      users.value = data.users
  
      summary.value = data.summary || {
        total_users: 0,
        active_users: 0,
        inactive_users: 0,
        total_bookings: 0
      }
  
      pagination.value = {
        page: data.pagination?.page || 1,
        per_page: data.pagination?.per_page || 10,
        total: data.pagination?.total || 0,
        pages: Math.max(data.pagination?.pages || 1, 1)
      }
  
      // Update the selected user's details if the record is still visible
      if (selectedUser.value) {
        const updatedUser = users.value.find(
          user => user.id === selectedUser.value.id
        )
  
        if (updatedUser) {
          selectedUser.value = updatedUser
        }
      }
  
    } catch (err) {
      console.error('Error loading users:', err)
  
      error.value =
        err.response?.data?.message ||
        err.message ||
        'Could not load users. Please try again.'
  
      users.value = []
  
    } finally {
      loading.value = false
    }
  }
  
  
  // Apply search and filters
  function applyFilters() {
    appliedSearch.value = searchInput.value.trim()
    pagination.value.page = 1
  
    loadUsers()
  }
  
  
  // Clear search and filters
  function clearFilters() {
    searchInput.value = ''
    appliedSearch.value = ''
    statusFilter.value = ''
    pagination.value.page = 1
  
    loadUsers()
  }
  
  
  // Change pagination page
  function changePage(newPage) {
    if (
      newPage < 1 ||
      newPage > pagination.value.pages ||
      newPage === pagination.value.page
    ) {
      return
    }
  
    pagination.value.page = newPage
    loadUsers()
  }
  
  
  // View user details
  function viewUser(user) {
    selectedUser.value = user
  }
  
  
  // Activate or deactivate a user
  async function changeUserStatus(user) {
    if (!user || changingUserId.value !== null) return
  
    const newStatus = !user.is_active
  
    const action = newStatus ? 'activate' : 'deactivate'
  
    const confirmed = window.confirm(
      `Are you sure you want to ${action} ${user.username}'s account?`
    )
  
    if (!confirmed) return
  
    changingUserId.value = user.id
    error.value = ''
    success.value = ''
  
    try {
      const response = await api.put(
        `/admin/users/${user.id}/status`,
        {
          is_active: newStatus
        }
      )
  
      success.value =
        response.data.message ||
        `User account ${action}d successfully.`
  
      // Refresh user list and summary
      await loadUsers()
  
    } catch (err) {
      console.error('Error updating user status:', err)
  
      error.value =
        err.response?.data?.message ||
        `Could not ${action} this user. Please try again.`
  
    } finally {
      changingUserId.value = null
    }
  }
  
  
  // Format date
  function formatDate(value) {
    if (!value) return '—'
  
    const parts = String(value).slice(0, 10).split('-')
  
    if (parts.length !== 3) return value
  
    return `${parts[2]}/${parts[1]}/${parts[0]}`
  }
  
  
  // Format date and time
  function formatDateTime(value) {
    if (!value) return '—'
  
    const date = new Date(value)
  
    if (Number.isNaN(date.getTime())) {
      return value
    }
  
    return date.toLocaleString('en-IN', {
      day: '2-digit',
      month: 'short',
      year: 'numeric',
      hour: '2-digit',
      minute: '2-digit'
    })
  }
  
  
  // Initial page load
  onMounted(() => {
    loadUsers()
  })
  </script>
  
  
  <style scoped>
  .users-page {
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
  
  
  /* Buttons */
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
  
  
  /* Messages */
  .success-message,
  .error-message {
    display: flex;
    align-items: center;
    gap: 10px;
    margin-bottom: 22px;
    padding: 13px 16px;
    border-radius: 9px;
    font-size: 14px;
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
    gap: 18px;
    margin-bottom: 25px;
  }
  
  .stat-card {
    display: flex;
    align-items: center;
    gap: 16px;
    min-width: 0;
    padding: 21px;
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
    width: 48px;
    height: 48px;
    border-radius: 11px;
    font-size: 21px;
  }
  
  .total-icon {
    background: #eff6ff;
    color: #2563eb;
  }
  
  .active-icon {
    background: #dcfce7;
    color: #15803d;
  }
  
  .inactive-icon {
    background: #fee2e2;
    color: #dc2626;
  }
  
  .bookings-icon {
    background: #f3e8ff;
    color: #9333ea;
  }
  
  .stat-card p {
    margin: 0 0 5px;
    color: #6b7280;
    font-size: 13px;
    font-weight: 500;
  }
  
  .stat-card h2 {
    margin: 0;
    color: #111827;
    font-size: 25px;
    font-weight: 750;
  }
  
  
  /* List Card */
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
    margin-bottom: 22px;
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
  
  .count-badge {
    padding: 7px 11px;
    border-radius: 20px;
    background: #f0fdf4;
    color: #15803d;
    font-size: 12px;
    font-weight: 700;
  }
  
  
  /* Search and Filters */
  .filter-bar {
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    gap: 12px;
    margin-bottom: 22px;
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
    font-size: 13px;
  }
  
  .search-button {
    min-height: 45px;
  }
  
  
  /* Table */
  .table-wrapper {
    width: 100%;
    overflow-x: auto;
  }
  
  .users-table {
    width: 100%;
    min-width: 950px;
    border-collapse: collapse;
    text-align: left;
  }
  
  .users-table thead {
    background: #f9fafb;
  }
  
  .users-table th {
    padding: 14px 13px;
    border-bottom: 1px solid #e5e7eb;
    color: #6b7280;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.5px;
    text-transform: uppercase;
    white-space: nowrap;
  }
  
  .users-table td {
    padding: 15px 13px;
    border-bottom: 1px solid #f1f5f9;
    color: #374151;
    font-size: 13px;
    vertical-align: middle;
  }
  
  .users-table tbody tr:hover {
    background: #fafafa;
  }
  
  
  /* User Information */
  .user-cell {
    display: flex;
    align-items: center;
    gap: 11px;
  }
  
  .user-avatar,
  .large-avatar {
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
    border-radius: 50%;
    background: #dcfce7;
    color: #15803d;
    font-weight: 750;
  }
  
  .user-avatar {
    width: 38px;
    height: 38px;
    font-size: 15px;
  }
  
  .user-name {
    display: block;
    color: #111827;
    font-weight: 650;
  }
  
  .user-id {
    display: block;
    margin-top: 4px;
    color: #9ca3af;
    font-size: 11px;
  }
  
  .contact-email {
    display: block;
    color: #374151;
    font-weight: 550;
  }
  
  .contact-phone {
    display: block;
    margin-top: 5px;
    color: #9ca3af;
    font-size: 11px;
  }
  
  .booking-count {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    color: #374151;
    font-weight: 650;
  }
  
  
  /* Account Status */
  .status-badge {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 6px 9px;
    border-radius: 20px;
    font-size: 10px;
    font-weight: 750;
    white-space: nowrap;
  }
  
  .status-badge.active {
    background: #dcfce7;
    color: #15803d;
  }
  
  .status-badge.inactive {
    background: #fee2e2;
    color: #b91c1c;
  }
  
  
  /* Actions */
  .action-buttons {
    display: flex;
    align-items: center;
    gap: 7px;
  }
  
  .view-button,
  .status-button {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 6px;
    padding: 8px 10px;
    border: 1px solid transparent;
    border-radius: 7px;
    font-size: 12px;
    font-weight: 600;
    white-space: nowrap;
    cursor: pointer;
    transition: 0.2s ease;
  }
  
  .view-button {
    border-color: #d1d5db;
    background: #fff;
    color: #374151;
  }
  
  .view-button:hover {
    border-color: #22c55e;
    background: #f0fdf4;
    color: #15803d;
  }
  
  .deactivate-button {
    border-color: #fecaca;
    background: #fff;
    color: #b91c1c;
  }
  
  .deactivate-button:hover:not(:disabled) {
    background: #fef2f2;
  }
  
  .activate-button {
    border-color: #bbf7d0;
    background: #fff;
    color: #15803d;
  }
  
  .activate-button:hover:not(:disabled) {
    background: #f0fdf4;
  }
  
  
  /* Loading and Empty States */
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
    margin-bottom: 12px;
    font-size: 35px;
  }
  
  .empty-state h3 {
    margin: 0;
    color: #374151;
    font-size: 16px;
  }
  
  .empty-state p {
    margin: 7px 0 0;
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
  
  
  /* Pagination */
  .pagination-section {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 15px;
    margin-top: 20px;
    padding-top: 18px;
    border-top: 1px solid #e5e7eb;
  }
  
  .pagination-section p {
    margin: 0;
    color: #6b7280;
    font-size: 12px;
  }
  
  .pagination-controls {
    display: flex;
    align-items: center;
    gap: 12px;
  }
  
  .page-button {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    padding: 8px 11px;
    border: 1px solid #d1d5db;
    border-radius: 7px;
    background: #fff;
    color: #374151;
    font-size: 12px;
    font-weight: 600;
    cursor: pointer;
  }
  
  .page-button:hover:not(:disabled) {
    border-color: #22c55e;
    color: #15803d;
  }
  
  .page-number {
    color: #6b7280;
    font-size: 12px;
    white-space: nowrap;
  }
  
  
  /* Details Modal */
  .modal-overlay {
    position: fixed;
    inset: 0;
    z-index: 1000;
    display: flex;
    align-items: center;
    justify-content: center;
    overflow-y: auto;
    padding: 25px;
    background: rgba(15, 23, 42, 0.55);
  }
  
  .details-modal {
    width: 100%;
    max-width: 650px;
    max-height: 90vh;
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
    font-size: 21px;
    font-weight: 750;
  }
  
  .modal-close {
    display: flex;
    align-items: center;
    justify-content: center;
    width: 34px;
    height: 34px;
    border: none;
    border-radius: 8px;
    background: #f3f4f6;
    color: #6b7280;
    cursor: pointer;
  }
  
  .modal-close:hover {
    background: #e5e7eb;
    color: #111827;
  }
  
  .modal-body {
    padding: 22px 25px;
  }
  
  .profile-summary {
    display: flex;
    align-items: center;
    gap: 15px;
    margin-bottom: 23px;
    padding: 16px;
    border: 1px solid #e5e7eb;
    border-radius: 11px;
    background: #fafafa;
  }
  
  .large-avatar {
    width: 55px;
    height: 55px;
    font-size: 22px;
  }
  
  .profile-summary h3 {
    margin: 0;
    color: #111827;
    font-size: 17px;
  }
  
  .profile-summary p {
    margin: 5px 0 9px;
    color: #6b7280;
    font-size: 12px;
  }
  
  .detail-section {
    margin-bottom: 22px;
  }
  
  .detail-section h3 {
    display: flex;
    align-items: center;
    gap: 9px;
    margin: 0 0 15px;
    color: #111827;
    font-size: 14px;
    font-weight: 750;
  }
  
  .detail-section h3 i {
    color: #16a34a;
  }
  
  .detail-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 13px;
  }
  
  .detail-item {
    display: flex;
    flex-direction: column;
    gap: 5px;
    min-width: 0;
    padding: 12px;
    border: 1px solid #f1f5f9;
    border-radius: 8px;
    background: #fafafa;
  }
  
  .detail-item span {
    color: #9ca3af;
    font-size: 11px;
  }
  
  .detail-item strong {
    overflow-wrap: anywhere;
    color: #374151;
    font-size: 13px;
    font-weight: 650;
  }
  
  .history-note {
    display: flex;
    align-items: flex-start;
    gap: 10px;
    padding: 13px;
    border: 1px solid #d1fae5;
    border-radius: 8px;
    background: #f0fdf4;
    color: #166534;
    font-size: 12px;
    line-height: 1.5;
  }
  
  .history-note i {
    flex-shrink: 0;
    font-size: 16px;
  }
  
  .modal-footer {
    display: flex;
    justify-content: flex-end;
    gap: 10px;
    padding: 15px 25px;
    border-top: 1px solid #e5e7eb;
  }
  
  
  /* Responsive */
  @media (max-width: 1000px) {
    .stats-grid {
      grid-template-columns: repeat(2, minmax(0, 1fr));
    }
  }
  
  @media (max-width: 650px) {
    .users-page {
      padding: 18px;
    }
  
    .page-header h1 {
      font-size: 25px;
    }
  
    .stats-grid {
      grid-template-columns: 1fr;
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
    .search-button,
    .filter-bar .secondary-button {
      flex: 1;
    }
  
    .pagination-section {
      align-items: flex-start;
      flex-direction: column;
    }
  
    .detail-grid {
      grid-template-columns: 1fr;
    }
  
    .modal-overlay {
      align-items: flex-start;
      padding: 12px;
    }
  
    .details-modal {
      max-height: 95vh;
    }
  
    .modal-header,
    .modal-body {
      padding: 18px;
    }
  
    .modal-footer {
      flex-wrap: wrap;
      padding: 15px 18px;
    }
  }
  </style>