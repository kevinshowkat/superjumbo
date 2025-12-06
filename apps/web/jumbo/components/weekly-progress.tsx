import moment from "moment";
import React from "react";
import Button from "react-bootstrap/Button";
import Card from "react-bootstrap/Card";
import CardDeck from "react-bootstrap/CardDeck";
import Container from "react-bootstrap/Container";
import Badge from "react-bootstrap/Badge";
import ProgressBar from "react-bootstrap/ProgressBar";
import Table from "react-bootstrap/Table";
import { LinkContainer } from "react-router-bootstrap";
import { Link, Redirect } from "react-router-dom";

import { faCheckCircle } from "@fortawesome/pro-solid-svg-icons";
import { faChevronUp } from "@fortawesome/pro-solid-svg-icons";
import { faGavel } from "@fortawesome/pro-solid-svg-icons";
import { FontAwesomeIcon } from "@fortawesome/react-fontawesome";
import StatsFragment from "jumbo/components/stats-fragment";
import { GameTimeDisplayAlt } from "jumbo/components/shared/game-time-display-alt";

export interface Props {
  stats: Map<string, number>;
  today?: string;
  userid?: number;
  username?: string;
}
const isWeekAlmostOver =
  moment().tz("America/New_York").endOf("isoWeek").toISOString() &&
  moment().toISOString() >
    moment()
      .tz("America/New_York")
      .endOf("isoWeek")
      .subtract(24, "hours")
      .toISOString();

const WeeklyProgress: React.FC<Props> = ({
  stats,
  today,
  userid,
  username,
}) => {
  return (
    <div>
      <div className="even-duller">
        <b>Your week</b>
      </div>
      <div>
        {(stats.get("weekly_score_total") || 0) >= 2500 ? (
          <div className="user-header">
            <div className="td-promo header-font-dob">
              $
              {((stats.get("weekly_score_total") || 0) / 100)
                .toFixed(2)
                .toLocaleString()}
            </div>
          </div>
        ) : (
          <>
            {(stats.get("weekly_score_total") || 0) >= 0 ? (
              <div className="user-header">
                <div className="nav-love header-font-dob">
                  $
                  {((stats.get("weekly_score_total") || 0) / 100)
                    .toFixed(2)
                    .toLocaleString()}
                </div>
              </div>
            ) : (
              <div className="user-header">
                <div className="nav-love header-font-dob">
                  -$
                  {(((stats.get("weekly_score_total") || 0) * -1) / 100)
                    .toFixed(2)
                    .toLocaleString()}
                </div>
              </div>
            )}
          </>
        )}

        <div className="nav-love">
          <Badge className="badge-warning">
            <b className="white">
              <GameTimeDisplayAlt
                endTime={moment()
                  .tz("America/New_York")
                  .endOf("isoWeek")
                  .toISOString()}
              />
            </b>
          </Badge>
          <small className="white">&nbsp;&nbsp;left this week</small>
        </div>
      </div>
      <Table className="table-sm money-pink" style={{ marginTop: 10 }}>
        <thead>
          <tr className="small money-pink">
            <th className="money-pink text-center">
              <span className="even-duller text-center small">Mon</span>
            </th>
            <th className="dow text-center">
              <span className="even-duller text-center small">Tue</span>
            </th>
            <th className=" text-center">
              <span className="even-duller text-center small">Wed</span>
            </th>
            <th className="dow text-center">
              <span className="even-duller text-center small">Thu</span>
            </th>
            <th className="dow text-center even-duller">
              <span className=" text-center small even-duller">Fri</span>
            </th>

            <th className="dow text-center even-duller">
              <span className="text-center">
                <span className=" text-center small white">Sat</span>
              </span>
            </th>

            <th className="dow text-center even-duller">
              <span className=" text-center small even-duller">Sun</span>
            </th>
          </tr>
        </thead>
        {today === "Saturday" ? (
          <>
            <td className="small text-center even-duller">
              ${stats.get("score_by_dow_mon")}
            </td>
            <td className="small text-center even-duller">
              ${stats.get("score_by_dow_tue")}
            </td>
            <td className="small text-center even-duller">
              ${stats.get("score_by_dow_wed")}
            </td>
            <td className="small text-center even-duller">
              ${stats.get("score_by_dow_thu")}
            </td>
            <td className="small text-center even-duller">
              ${stats.get("score_by_dow_fri")}
            </td>
            {stats ? (
              <td className="small text-center white">
                <b>${(stats.get("weekly_score_total") || 0) / 100}</b>
              </td>
            ) : null}
            <td className="small text-center even-lighter"></td>
          </>
        ) : null}
      </Table>
    </div>
  );
};

export default WeeklyProgress;
