# Idea 15 template: distributed-lag nonlinear model for heat and cirrhosis deaths.
# Expects a data frame `d` with columns: deaths, tmean (monthly mean temp anomaly), month, year, pop, state.
# Not run against real data. Requires the dlnm and splines packages.
library(dlnm); library(splines)
cb <- crossbasis(d$tmean, lag = 2,
                 argvar = list(fun = "ns", df = 3),
                 arglag = list(fun = "ns", df = 2))
fit <- glm(deaths ~ cb + factor(month) + ns(year, 2) + factor(state) + offset(log(pop)),
           family = quasipoisson(), data = d)
pred <- crosspred(cb, fit, cen = median(d$tmean), by = 0.5)
plot(pred, "overall", xlab = "Temperature anomaly", ylab = "Rate ratio")
