import { toast } from "sonner"

/**
 * The one way to give feedback after an action: a toast. Call it from client
 * code (an event handler or an effect); the toast area is rendered once by
 * AppProviders. For a message that must stay on the page, use an Alert.
 */
export const notify = {
  success: (message: string, description?: string) =>
    toast.success(message, { description }),
  error: (message: string, description?: string) =>
    toast.error(message, { description }),
  info: (message: string, description?: string) =>
    toast.info(message, { description }),
  warning: (message: string, description?: string) =>
    toast.warning(message, { description }),
  promise: <T>(
    promise: Promise<T>,
    messages: { loading: string; success: string; error: string }
  ) => toast.promise(promise, messages),
}
