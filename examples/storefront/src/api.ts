import { getFeaturedProduct } from "./service";

export function getProductResponse() {
  return { data: getFeaturedProduct() };
}
