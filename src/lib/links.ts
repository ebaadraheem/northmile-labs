import { contact } from "@/config/site";
import { isUnfilled } from "./utils";

/** Booking CTA falls back to the on-site booking section until a real link is set. */
export const bookingHref = () => (isUnfilled(contact.bookingUrl) ? "/contact#book" : contact.bookingUrl);
export const whatsappHref = () => (isUnfilled(contact.whatsappLink) ? "/contact" : contact.whatsappLink);
export const mailHref = () => (isUnfilled(contact.email) ? "/contact" : `mailto:${contact.email}`);
