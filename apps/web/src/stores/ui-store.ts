import { create } from 'zustand';

interface UiState {
  sidebarOpen: boolean;
  rightPanelOpen: boolean;
  activeTab: string;
  toggleSidebar: () => void;
  toggleRightPanel: () => void;
  setActiveTab: (tab: string) => void;
}

export const useUiStore = create<UiState>((set) => ({
  sidebarOpen: true,
  rightPanelOpen: false,
  activeTab: 'overview',
  toggleSidebar: () => set((state) => ({ sidebarOpen: !state.sidebarOpen })),
  toggleRightPanel: () => set((state) => ({ rightPanelOpen: !state.rightPanelOpen })),
  setActiveTab: (tab: string) => set({ activeTab: tab }),
}));