import { defineStore } from 'pinia';

interface Notification {
  type: 'success' | 'error' | 'warning' | 'info';
  message: string;
  timeout?: number;
}

export const useNotificationStore = defineStore('notification', {
  state: () => ({
    notifications: [] as Notification[],
  }),

  actions: {
    show(notification: Notification) {
      this.notifications.push(notification);
      if (notification.timeout !== 0) {
        setTimeout(() => {
          this.remove(notification);
        }, notification.timeout || 5000);
      }
    },

    success(message: string, timeout?: number) {
      this.show({ type: 'success', message, timeout });
    },

    error(message: string, timeout?: number) {
      this.show({ type: 'error', message, timeout });
    },

    warning(message: string, timeout?: number) {
      this.show({ type: 'warning', message, timeout });
    },

    info(message: string, timeout?: number) {
      this.show({ type: 'info', message, timeout });
    },

    remove(notification: Notification) {
      const index = this.notifications.indexOf(notification);
      if (index > -1) {
        this.notifications.splice(index, 1);
      }
    },

    clear() {
      this.notifications = [];
    },
  },
});
